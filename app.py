import json
import sys
import time
import requests

BASE_URL = "https://api.cobli.co/public/v1/drivers"

HEADERS = {
    "accept": "application/json",
    "cobli-api-key": "6I4ogeJ.1d7ff32a-9e45-40e9-8f7b-2239b6e0b830",
}

def extract_items(payload):
    """Tenta extrair a lista de registros da resposta JSON em formatos comuns."""
    if isinstance(payload, list):
        return payload
    if not isinstance(payload, dict):
        return []

    for key in ("data", "items", "results", "drivers"):
        value = payload.get(key)
        if isinstance(value, list):
            return value

    # fallback: primeira lista encontrada no dicionário
    for value in payload.values():
        if isinstance(value, list):
            return value
    return []

def fetch_all_drivers(limit_per_page=2000, initial_page=1, delay_seconds=0.2, timeout_seconds=30):
    all_records = []
    page = initial_page

    while True:
        params = {"limit": limit_per_page, "page": page}
        try:
            response = requests.get(BASE_URL, headers=HEADERS, params=params, timeout=timeout_seconds)
        except requests.RequestException as exc:
            print(f"Erro de rede na página {page}: {exc}", file=sys.stderr)
            break

        if response.status_code != 200:
            print(f"Falha ao buscar página {page} (status {response.status_code}): {response.text}", file=sys.stderr)
            break

        try:
            payload = response.json()
        except ValueError:
            print(f"Resposta não é JSON válido na página {page}: {response.text[:200]}...", file=sys.stderr)
            break

        items = extract_items(payload)

        if not items:
            # Sem itens: fim da paginação
            print(f"Página {page} sem itens. Encerrando.")
            break

        all_records.extend(items)
        print(f"Coletados {len(items)} itens na página {page}. Total: {len(all_records)}")

        # Heurística: se retornou menos que o limite, provavelmente acabou
        if len(items) < limit_per_page:
            break

        page += 1
        if delay_seconds:
            time.sleep(delay_seconds)

    return all_records

def main():
    records = fetch_all_drivers()
    output_file = "drivers.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
    print(f"Salvo {len(records)} registros em {output_file}")

if __name__ == "__main__":
    main()