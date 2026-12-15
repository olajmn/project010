# Demo

The public demo's checks in front of the API: one shared password, sessions, and limits (`workflow/docs/demo.md`). Off unless `DEMO_MODE` is set.

## What belongs here

- `check.py`: `guard()`, run before every request: login, logout, a session's sandbox, and the answers that stop a request (401, 403, 413, 429, or the login page).
- `middleware.py`: runs `guard()` in front of the FastAPI app.
- `sessions.py`: sessions, in memory only; a restart logs everyone out.
- `limits.py`: rate limits, in memory, per IP, per session, and for the whole demo.
- `settings.py`: the demo's settings, read once from the environment.

What it needs: Storage's sandboxes (`doors/disk/sandboxes.py`). What it gives: `demo_guard` to `doors/browser/app.py`, and the settings `doors/browser/routes/setting.py` reads.

## Rules

- `check.py` points Storage at a visitor's sandbox directly: the sandbox is the setting, which the hall does not name (`workflow/docs/05-decisions.md` #98).
- Nothing in the hall imports from here.

## In the principle's words

- **Word:** a six; no role word fits: it is a setting the hall can stand in, not a part of the hall (The front)
- **Relative to:** `screen/`
- **Test:** the hall names no setting (The front)
- **Held by:** `screen/`
- **Holds:** its files, as threes; `check.py` and `middleware.py` are one part in two files
