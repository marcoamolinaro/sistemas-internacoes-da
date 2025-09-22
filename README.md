# Sistema de Internações — Protótipo (Python 3.12+)

Protótipo mínimo em **Dash** com **Bootstrap**, utilizando **ucimlrepo** (dataset Iris), **pandas**, **plotly** e exploração de dados com **pandas** e **plotly** (sem **ML** neste início).

## Requisitos
- Python 3.12+
- Dependências: veja `requirements.txt`

## Como rodar
```bash
# 1) (Opcional) criar venv
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# 2) Instalar dependências
pip install -r requirements.txt

# 3) Executar
python run.py
```

A aplicação subirá em http://127.0.0.1:8050

## Teste rápido (smoke test)
```bash
python -m tests.smoke_test
```

Esse teste verifica:
- Carregamento de dados via `ucimlrepo`

## Estrutura
```
sis_internacoes_prototipo_py/
├─ app/
│  └─ app.py
├─ components/
│  └─ layout.py
├─ data/
│  └─ loader.py
├─ ml/
│  └─ model.py
├─ assets/
│  └─ custom.css
├─ tests/
│  └─ smoke_test.py
├─ requirements.txt
├─ run.py
└─ README.md
```
