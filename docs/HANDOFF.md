# Handoff
status: active
date: 2026-11-02
from-chat-tokens: 300000

## Goal
Bring mortgage_pro (Flask API + React/Vite SPA) to done after the readiness audit (docs/AUDIT_2026-10-24.md). Doable work is finished; only owner decisions and infra remain.

## State
- Done: audit, backend fixes (validation incl. 0, generic errors, CORS allowlist, rate limit, 1 MB/100-year caps, seeded forecast), CRA to Vite 8, Docker fixed and verified, tests, LICENSE, README rewrite with screenshots, CHANGELOG, DEPLOY_CHECKLIST.
- Evidence: pytest 29 passed, vitest 3 passed, vite build ok, npm audit 3 moderate (tailwind 3, build-time), docker compose -p audit-mortgage built and ran (backend healthy, SPA and /api ok), then removed.
- Running: nothing (my backend/dev servers and docker project were stopped and removed).
- Branch/commit: chore/audit @ eb849eaa, tree clean, 21 local commits ahead of origin/master, NOT pushed.

## Decisions
- backend/.env, .venv, node_modules, pycache untracked from the index; files kept locally - git history still holds them.
- Rate limiter is in-process, so gunicorn runs 1 worker; replace with Redis before scaling.
- Python deps are version-bounded ranges, no lock file (pip is blocked by SSL interception here).
- Backend tests run with the old project .venv site-packages appended to sys.path (root .venv is broken: missing Python313).

## Next
1. Wait for the owner's answers (see Open questions); nothing doable is left without them.
2. Once pip works: recreate .venv, run pip install -r backend/requirements-dev.txt, generate a lock file, rerun pytest.
3. Add ruff/ESLint config and a real currency-rates source if the owner wants them.

## Open questions
- Rewrite git history (filter-repo) and force-push to drop .env/.venv/node_modules from GitHub (.git ~114 MB)? Needs explicit yes; nothing was pushed.
- Real OPENAI_API_KEY for AI features (committed .env held only a placeholder); hosting, domain, TLS.

## Traps
- Files are CRLF on disk; use newline-aware replacements, a silent no-op replace once hid a missing fix.
- nginx location blocks with add_header drop server-level headers; repeat them per location.
- Cyrillic-free path ok, but Windows heredocs through bash can fail; write files with the Write tool.

## Verify
- `git status --short` (empty) and `git log origin/master..HEAD --oneline` (21 commits)
- `python -m pytest backend/tests` (29 passed; needs Flask installed)
- `cd frontend && npm test && npm run build`
