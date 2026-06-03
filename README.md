# RythuMitra AI

RythuMitra AI is a Python and Streamlit platform for farmer support services. It brings crop recommendations, weather insights, market prices, nearby agricultural services, government schemes, disease assistance, and an AI farming chatbot into one modular application.

## Features

- Crop recommendation and seasonal planning.
- Weather forecasts with farming advisories.
- Market price views for crop decision support.
- Government scheme guidance.
- Nearby service discovery for agricultural inputs and support.
- AI chatbot and RAG-oriented agriculture assistance.
- Streamlit user interface with modular frontend pages.

## Tech Stack

- Python 3.11
- Streamlit
- FastAPI and Uvicorn
- Pandas and NumPy
- LangChain, transformers, FAISS, and translation utilities
- Pytest, Ruff, Mypy, Bandit, Pylint, Flake8, Vulture, Semgrep, pip-audit, Gitleaks, and pre-commit for quality and security

## Setup

```bash
python -m venv .venv
. .venv/Scripts/activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
copy .env.example .env
streamlit run app.py
```

On Linux or macOS, use `source .venv/bin/activate` and `cp .env.example .env`.

## Configuration

Local configuration belongs in `.env`. Do not commit real keys or secrets. Required variables are documented in `.env.example`.

Useful variables include:

- `WEATHERAPI_KEY`
- `GROQ_API_KEY`
- `OPENWEATHER_API_KEY`
- `BACKEND_URL`
- `MAP_DEFAULT_LAT`
- `MAP_DEFAULT_LON`

## Quality Checks

```bash
ruff check .
ruff format --check .
mypy .
flake8 .
pylint ai backend frontend maps modules scripts utils app.py
vulture
bandit -c pyproject.toml -r .
semgrep scan --config .semgrep.yml
pip-audit -r requirements.txt
pytest
```

Install and run pre-commit hooks:

```bash
pre-commit install
pre-commit run --all-files
```

## Documentation

- `USER_MANUAL.md` explains how to use the application.
- `AGENTS.md` documents the modular agent architecture.
- `CONTRIBUTING.md` explains contribution expectations.
- `SECURITY.md` explains responsible disclosure.
- `specs/` contains Spec-Kit feature specifications.

## License

RythuMitra AI is licensed under the GNU Affero General Public License v3.0 or later. See `LICENSE`.
