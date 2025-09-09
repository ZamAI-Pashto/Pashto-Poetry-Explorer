# Pashto-Poetry-Explorer

A FastAPI backend for generating and exploring Pashto poetry.

## Quick Start (Local)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
uvicorn app.main:app --app-dir backend --reload
```

Open http://localhost:8000/docs

## Tests

```bash
pytest -q backend
```

## Environment

- `DATABASE_URL` (default: `sqlite:///./poetry.db`)
- `OPENAI_API_KEY` (optional)
- `OPENAI_MODEL` (default: `gpt-4o-mini`)

## Docker

```bash
docker compose up --build
```

## Endpoints

- GET `/health` – service status
- POST `/generate` – generate poem (local or OpenAI)
- GET `/poems` – list poems
- GET `/poems/{id}` – get poem
- POST `/poems` – create poem

## Roadmap

- Poet and Category CRUD with richer metadata
- Auth (JWT) for favorites and admin panel
- Search and filters (Postgres + trigram)
- Rhyme schemes, meter presets, caching
- Frontend SPA (React/Next.js)
