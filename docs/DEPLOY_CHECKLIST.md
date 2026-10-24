# Deploy checklist (not executed - nothing was deployed)

## Done in repo
- [x] Dockerfiles (backend: gunicorn, non-root, healthcheck; frontend: build -> nginx), compose with internal backend and 127.0.0.1-bound web port
- [x] nginx SPA fallback + `/api/` proxy + security headers
- [x] Env-driven config (CORS, limits, debug, host/port)
- [x] Tests: `python -m pytest backend/tests`, `npm test`

## Needs owner / infra
- [ ] Real `OPENAI_API_KEY` in `backend/.env` on the server (or secret manager); rotate any key ever committed
- [ ] Hosting (VPS/PaaS), domain, TLS (reverse proxy such as Caddy/Traefik or cloud LB) and set `CORS_ORIGINS` to the https origin
- [ ] Change compose port binding (`127.0.0.1:${WEB_PORT}`) if the proxy runs on another host
- [ ] If more than one gunicorn worker/replica is used: replace the in-process rate limiter with a shared store (Redis)
- [ ] Log collection and uptime monitoring on `GET /` (healthcheck endpoint)
- [ ] No database: no backups needed. Currency rates are static demo values - replace with a real rates source before real use
- [ ] Decide on git history rewrite (venv/node_modules/.env are in pushed history, repo ~114 MB)
- [ ] Pin Python dependencies with a lock file (`pip-compile`/`uv lock`) once pip/network works on the build machine
