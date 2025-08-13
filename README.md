## Cobli — Pesquisa de Drivers

Aplicação simples para coletar a lista de motoristas via API pública da Cobli, salvar em `drivers.json` e pesquisar os registros tanto pelo terminal (CLI) quanto por uma interface web estática (`index.html`).

### Funcionalidades
- **Coleta de dados (app.py)**: faz paginação na API pública da Cobli e salva todos os registros em `drivers.json`.
- **Busca via terminal (seach.py)**:
  - Filtros por texto (nome, código, registro, CPF) ou por campo específico.
  - Listagem resumida, visualização detalhada por índice, busca por `driver_code` e por `id` exatos.
  - Modo interativo com comandos rápidos.
- **Interface web (index.html)**:
  - Carrega `drivers.json` e exibe uma tabela com filtros rápidos por campo (ID, Nome, CPF, Registro, Código) e pesquisa por texto.
  - Exibição de colunas úteis, incluindo campos de CNH (`license`).

### Estrutura do projeto
```
Cobli/
  app.py          # Coleta na API e salva drivers.json
  seach.py        # CLI para busca e visualização
  index.html      # Interface web estática para consulta
  drivers.json    # Base local com os motoristas (gerado por app.py)
```

### Pré‑requisitos
- Python 3.8+
- Pacote Python: `requests`
- Navegador moderno (para abrir `index.html`)

Instalação rápida (Windows PowerShell):
```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install requests
```

### Coletar/atualizar a base (`drivers.json`)
```
python app.py
```
O script paginará a API e salvará todos os registros em `drivers.json` na raiz do projeto.

Observação de segurança: a chave de API está definida atualmente em `app.py` no cabeçalho `cobli-api-key`. Recomenda‑se mover essa chave para uma variável de ambiente e nunca commitá‑la em repositórios públicos.

### Uso via Terminal (CLI)
Executar em modo interativo (padrão):
```
python seach.py
```
Comandos no modo interativo:
- Digite um número (ex.: `3`) para ver os detalhes do item pelo índice da lista.
- Use `/texto` para filtrar por substring (nome, código, registro, CPF).
- Use `f campo=valor` para filtrar por um campo específico (`name`, `driver_code`, `registry_id`, `cpf`).
- `*` limpa os filtros; `q` sai.

Execuções não interativas (exemplos):
```
# Listar registros (pode combinar com --search/--field)
python seach.py --list

# Buscar por texto em múltiplos campos
python seach.py --search "JOSE"

# Filtrar por campo específico
python seach.py --field registry_id --search 05 --list

# Buscar registro exato por driver_code
python seach.py --driver_code QI5Z00

# Buscar registro exato por id
python seach.py --id 685165a8-10c0-41eb-a99c-c5511ab49695

# Mostrar detalhes do 3º item da lista filtrada
python seach.py --search "WESLEY" --index 3
```

Parâmetros úteis:
- `--file` caminho alternativo para o `drivers.json` (padrão: `drivers.json`).
- `--list` lista os itens (após aplicar filtros) e sai.
- `--search` texto para filtrar por substring.
- `--field` restringe o filtro a um campo: `name`, `driver_code`, `registry_id`, `cpf`.
- `--index` mostra detalhes de um item pelo índice da lista filtrada (1‑baseado).
- `--driver_code` ou `--id` fazem busca exata e exibem o registro completo.

### Uso via Interface Web
1) Garanta que `drivers.json` está na mesma pasta que `index.html`.
2) Abra `index.html` no navegador.
3) Digite o termo no campo de busca e clique em "Aplicar" (ou pressione Enter). Use os botões de filtro para restringir por campo.

Se o navegador bloquear o carregamento local de `drivers.json`, sirva a pasta via HTTP:
```
python -m http.server 8000
# então acesse: http://localhost:8000
```

### Formato dos dados (drivers.json)
`drivers.json` é uma lista de objetos com a estrutura aproximada:
```
{
  "id": "<uuid>",
  "name": "<nome>",
  "cpf": "<cpf>" | null,
  "registry_id": "<registro>",
  "phone_numbers": ["<fone>", ...],
  "active": true,
  "driver_code": "<código>",
  "license": {
    "number": "<número CNH>" | null,
    "acquired_at": "YYYY-MM-DD" | null,
    "expire_at": "YYYY-MM-DD" | null,
    "category": "A|B|C|D|E|AD|AE"
  }
}
```

### Dicas e solução de problemas
- "drivers.json não encontrado": execute `python app.py` para gerar o arquivo.
- "drivers.json não contém uma lista na raiz": verifique o conteúdo ou gere novamente com `app.py`.
- "Falha ao carregar dados" no `index.html`: sirva a pasta com `python -m http.server 8000` e acesse via navegador (`http://localhost:8000`).
- Acentos e caixa: a busca normaliza acentos e usa comparação sem diferenciação de maiúsculas/minúsculas.

### Notas sobre segurança
- Nunca exponha/chaveie em repositórios públicos a sua chave da Cobli. Prefira variáveis de ambiente e rotação periódica de credenciais.


