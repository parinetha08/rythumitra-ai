# Contributing to RythuMitra AI

Thank you for helping improve RythuMitra AI. The project supports farmers with crop planning, weather insights, market prices, nearby services, government schemes, and an AI assistant.

## Getting Started

1. Fork or clone the repository.
2. Create a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

4. Copy `.env.example` to `.env` and add local API keys when needed.
5. Run the app:

```bash
streamlit run app.py
```

## Development Checks

Run these checks before opening a merge request:

```bash
pre-commit run --all-files
pytest --cov=. --cov-report=term-missing --cov-fail-under=60
```

## Commit Style

Use conventional commits so the changelog can be generated automatically:

- `feat: add weather alert card`
- `fix: handle missing market price data`
- `docs: update setup steps`

## Merge Request Guidelines

- Keep changes focused.
- Add or update tests for changed behavior.
- Do not commit secrets, local `.env` files, generated caches, or private data.
- Document user-facing changes in `CHANGELOG.md` when appropriate.
