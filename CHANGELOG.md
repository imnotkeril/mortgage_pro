# Changelog

## Unreleased (chore/audit)
### Fixed
- Backend failed to import (IndentationError in `core/ai/expense_analyzer.py`).
- Validation rejected `0` values (0% rate, 0% rent growth); invalid types/JSON/huge terms now return 400, not 500.
- 500 responses and the AI chatbot no longer leak exception text or key fragments.
- Forecast "ml" model is deterministic (fixed seed).
- Calculator now computes on first load.
- nginx: `/index.html` was served from the wrong root; Docker build paths and gunicorn module path.
### Security
- CORS allowlist (`CORS_ORIGINS`), per-IP rate limit, 1 MB body limit, 100-year term cap.
- Debug off and 127.0.0.1 by default; Docker backend runs as non-root and is not published.
- `backend/.env`, `.venv`, `node_modules` removed from git index; `.env.example` added.
### Changed
- Frontend migrated from Create React App to Vite 8 (npm audit: 64 -> 3 moderate, build-time only).
- Requirements trimmed to what is imported (dropped streamlit, spacy, plotly, matplotlib, forex-python) and version-bounded.
### Added
- pytest suite (29 tests), vitest smoke tests, LICENSE (MIT), CHANGELOG, `docs/DEPLOY_CHECKLIST.md`.
