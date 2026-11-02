# Mortgage Calculator Pro

Web app for analysing a mortgage: payment schedules, property value forecast, rent-vs-buy, multi-currency view, what-if scenarios (early repayment, restructuring, insurance, floating central-bank rate) and an optional OpenAI-based advisor.

Stack: **React 18 + Vite + Tailwind + Recharts** (frontend) and **Flask + pandas/NumPy/scikit-learn** (backend, stateless, no database). License: MIT.

![Calculator](docs/img/01-calculator.png)

## Features

| Tab | What it does |
|---|---|
| Calculator | Annuity and differentiated schedules, monthly payment, total interest/overpayment, balance and payment-structure charts, yearly table |
| Forecast | Property value projection (linear, exponential, "machine learning" model), inflation-adjusted value, regional adjustment |
| Rent vs Buy | Month-by-month net worth of buying vs renting and investing the difference, break-even month |
| Currency | Same loan in several currencies with an assumed annual FX drift |
| Scenarios | Early repayments (reduce term / reduce payment), restructuring, insurance impact, floating rate tied to a central-bank rate path |
| AI Assistant | Chatbot, scenario recommendations, expense extraction from free text (needs an OpenAI key) |

<table>
<tr><td><img src="docs/img/02-forecast.png" alt="Forecast"></td><td><img src="docs/img/03-rent-vs-buy.png" alt="Rent vs Buy"></td></tr>
<tr><td><img src="docs/img/04-currency.png" alt="Currency"></td><td><img src="docs/img/05-scenarios.png" alt="Scenarios"></td></tr>
</table>

## Quick start

Requirements: Python 3.10+, Node.js 20.19+ (22 recommended). Docker is optional.

### Backend (http://127.0.0.1:5000)

```bash
python -m venv .venv
.venv\Scripts\activate              # Linux/macOS: source .venv/bin/activate
pip install -r backend/requirements.txt
python backend/run.py
```

### Frontend (http://localhost:5173)

```bash
cd frontend
npm install
npm run dev
```

The dev server proxies `/api` to `127.0.0.1:5000`, so start the backend first.

### Docker

```bash
docker compose up --build
```

Open http://localhost:8080. nginx serves the built SPA and proxies `/api/` to the backend container; the backend port is not published. Change the host port with `WEB_PORT`.

## Configuration

Everything is optional. For the AI tab copy `backend/.env.example` to `backend/.env` and set `OPENAI_API_KEY` (never commit `.env`).

| Variable | Default | Purpose |
|---|---|---|
| `OPENAI_API_KEY` | none | Enables `/api/ai/*`; without it they return 503 |
| `OPENAI_MODEL` | `gpt-4` | Model name |
| `CORS_ORIGINS` | localhost dev origins | Comma-separated allowed origins |
| `RATE_LIMIT_PER_MIN` / `AI_RATE_LIMIT_PER_MIN` | `120` / `10` | Per-IP limits |
| `FLASK_DEBUG` | off | `1` enables the Flask debugger (dev only) |
| `HOST` / `PORT` | `127.0.0.1` / `5000` | Dev server bind address |
| `VITE_API_URL` (frontend, build time) | `/api` | API base URL |
| `WEB_PORT` (compose) | `8080` | Host port for the web container |

## API

All endpoints are `POST` with a JSON body, except `GET /` (health). Errors are `{"error": "..."}` with 400/413/429/500/503; request body is capped at 1 MB and terms at 100 years.

`/api/calculate`, `/api/forecast`, `/api/compare`, `/api/currency`, `/api/scenarios/{early_repayment,restructuring,insurance,central_bank_rate}`, `/api/ai/{chat,recommend,analyze-expenses}`

```bash
curl -X POST http://127.0.0.1:5000/api/calculate -H "Content-Type: application/json" \
  -d '{"loanAmount":300000,"interestRate":6,"loanTermYears":30,"paymentType":"annuity"}'
```

## Tests

```bash
pip install pytest
python -m pytest backend/tests      # 29 tests: core maths and API behaviour
cd frontend && npm test             # vitest, 3 smoke tests
cd frontend && npm run build        # production build to frontend/dist
```

## Project structure

```
backend/
  api/app.py          Flask app factory, routes, validation, CORS, rate limit
  core/               calculators, forecast, comparison, currency, scenarios
  core/ai/            OpenAI chatbot, recommender, expense analyzer
  tests/              pytest suite
  run.py              dev runner
  Dockerfile          gunicorn, non-root, healthcheck
frontend/
  src/components/     calculator, forecast, comparison, currency, scenarios, ai, layout
  src/contexts/       app state and currency formatting
  src/api/            axios client
  nginx.conf          SPA fallback + /api proxy
docker-compose.yml
docs/                 AUDIT_2026-10-24.md, DEPLOY_CHECKLIST.md, STATE.md, plan.md, img/
```

## Status and known limitations

Working: all calculation endpoints and UI tabs, tests, production build, Docker stack (verified locally).

- Not production-ready yet: no hosting/TLS setup, see [docs/DEPLOY_CHECKLIST.md](docs/DEPLOY_CHECKLIST.md).
- Exchange rates are **static demo values** for USD, EUR, RUB, JPY only.
- The "machine learning" forecast fits a regression to synthetic data (fixed seed); treat it as an illustration, not a prediction.
- AI features need your own OpenAI key and send the entered text to OpenAI. Not financial advice.
- The rate limiter is in-process (one gunicorn worker); use a shared store before scaling out.
- Python dependencies are version-bounded but not locked; no linter is configured.
- The git history of the GitHub repo still contains `.venv`, `node_modules` and a placeholder `.env` from early commits (see the audit report).

## License

MIT, see [LICENSE](LICENSE).
