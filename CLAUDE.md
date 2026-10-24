# Mortgage Pro

Mortgage calculator: Flask API (`backend/`) + React SPA (`frontend/`, Vite). Router: webapp/tool.

## Commands
- Backend: `python backend/run.py` (127.0.0.1:5000, debug off unless `FLASK_DEBUG=1`)
- Backend tests: `python -m pytest backend/tests`
- Frontend: `cd frontend && npm install && npm run dev | build | test`
- Docker: `docker compose up --build` (nginx on 127.0.0.1:8080 proxies `/api/`)

## Rules
- Never commit `.env*` (only `.env.example`). Never print the OpenAI key.
- Never push; local commits on `chore/audit`.
- Docs: `docs/STATE.md` (resume point), `docs/plan.md`, `docs/AUDIT_2026-10-24.md`.
