# Backend

The Python package that keeps each project as a persistent tree of parts: the hall, and the three ways in to it.

## What belongs here

- `project/`: the hall: a project, its tree, its changes, its chat, its accounts.
- `identity/`: every id the app makes.
- `api/`: the way in from the browser.
- `storage/`: the way in to `data/`.
- `model/`: the way in to the language model.
- `seed/`: tools that build and check a data folder through the hall; not a part.

The table of the parts, with their roles, is in `workflow/docs/03-architecture.md` § 1.

What it needs: `data/` and a language model. What it gives: the API that `app/server.py` serves.

## Rules

- Everything enters through the API, and only Storage touches `data/` (`workflow/docs/03-architecture.md` § 4).
- Nothing in the hall imports the API, and Model imports nothing of the hall (`workflow/docs/05-decisions.md` #100).
- Modules import each other as `backend.…`, so scripts run from `app/` with `-m`.

## In the principle's words

- **Word:** a nine
- **Relative to:** `app/backend/` itself; a six relative to `app/`
- **Test:** it names its sixes, never a three directly (Nine)
- **Held by:** `app/`
- **Holds:** the sixes above, and `seed/` as tools
