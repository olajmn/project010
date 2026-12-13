# app

The application, built toward `workflow/docs/03-architecture.md` (top-level `workflow/docs/`). See `workflow/docs/04-current-state.md` for what actually runs today.

Run with `-m` from within `app/` (its own root) — use `.venv/bin/python`,
not system Python, since `ollama` (see `requirements.txt`) is only
installed there:

```
cd app && .venv/bin/python -m server
```
