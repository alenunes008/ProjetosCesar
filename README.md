# Flask CPF Validation API

API REST simples em Flask para validar CPFs (GET /validate-cpf?cpf=...).

## Quick start (local)

```bash
# criar e ativar venv (macOS)
python3 -m venv .venv
source .venv/bin/activate

# instalar dependências
pip install -r requirements.txt

# rodar a aplicação
python run.py
```

## Endpoint
- `GET /validate-cpf?cpf=<cpf>` — retorna JSON: `{ "cpf": "...", "valid": true|false, "reason": "..." }`

## Teste com curl
```bash
curl -s "http://127.0.0.1:5000/validate-cpf?cpf=111.444.777-35" | jq
```

## Estrutura de diretórios
```
flask-cpf-api/
├── app/
│   ├── __init__.py
│   ├── routes.py
│   └── validators.py
├── prompts/
│   └── prompt.md
├── requirements.txt
├── run.py
├── README.md
└── LICENSE
```

## Como enviar para um repositório remoto
1. Crie um repositório remoto (GitHub/GitLab).
2. Adicione remote e faça push:

```bash
git remote add origin <REMOTE_URL>
git branch -M main
git push -u origin main
```

Se quiser, posso tentar criar o repositório remoto automaticamente (preciso do `gh` CLI autenticado) ou você pode me passar o URL remoto para eu adicionar e empurrar.
# ProjetosCesar
