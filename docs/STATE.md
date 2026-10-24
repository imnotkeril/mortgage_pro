# STATE
- 2026-10-24 adopted into workflow; branch chore/audit; see plan.md
## Needed from owner
- OPENAI_API_KEY (real) for AI features; rotate any real key ever committed
- Decide: rewrite git history (filter-repo) + force-push to drop venv/node_modules/.env from GitHub (no push done)
- Hosting/domain/TLS
## Log
- backend T1-T4 done: 28 pytest passed (python -m pytest backend/tests; flask 2.3.3 from old venv, pip blocked by SSL); requirements pinned as ranges only - no lock file (pip unavailable)
