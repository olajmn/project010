# app

The application: a Python backend that keeps each project as a persistent tree of parts, and the TypeScript UI that shows it, with the files that start it locally and run it as the public demo. Built toward `workflow/docs/03-architecture.md`; what runs today is in `workflow/docs/04-current-state.md`.

## What belongs here

The source, one Python package per role (`workflow/TODO.md` 115):

- `center/`: the hall: a project's nodes, tree, changes, record, timeline, current state, chat, and ids.
- `desk/`: who is looking, and what they hold: accounts and saved trees.
- `faculties/`: rules the hall uses, naming no door: the tree as text both ways, the clock, the model's budget.
- `doors/`: the porticos: `browser/` (the API), `disk/` (Storage), `model/` (Model) and `folders/` (Add folder).
- `screen/`: the front: `ui/`, the pages in the browser, built to `screen/ui/dist/` (`screen/ui/README.md`), and `demo/`, the public demo's checks.
- `tools/`: serves the work, not part of the app: `seed/`, and `test_import_direction.py`, the test of which role folders may import which.

Beside it:

- `data/`: the projects, as plain JSON; git-ignored, never in the demo's image.
- `demo_seed/`: the data every demo visitor starts with, built by `tools/seed/build.py`.
- `server.py`: starts the process and picks its host.
- `Dockerfile`, `.dockerignore`, `fly.toml`: build and run the public demo (`workflow/docs/demo.md`). They sit at this folder's root because Docker and Fly.io read them from the root of the build context, which is `app/`.
- `pyproject.toml`, `requirements.txt`, `.venv/`: the settings for pytest, Ruff and mypy, the dependencies, and the local environment (git-ignored).

What it needs: Python 3.14 and Node.js, and a language model through Ollama locally or OpenRouter in the demo. What it gives: the app at http://localhost:8000/, or the demo at https://demo-one.fly.dev.

## Rules

- Everything the application needs lives here, not at the repository root: its own `.venv/`, `requirements.txt` and `data/` (`workflow/CONVENTIONS.md` § Project structure).
- Scripts run from this folder with `-m`, since each role folder is a package: `.venv/bin/python -m server`.
- The backend does not import the UI, and the UI reaches the backend only through the API.
- `data/` is never committed and never copied into the demo's image (`.dockerignore`).

## In the principle's words

`app/` is held by the repository, beside `workflow/`, which serves the work on it and is not part of it. Relative to itself it is a nine, holding the role folders above; each folder's own words come with its readme (`workflow/TODO.md` 115 iii). `data/` and `demo_seed/` lie beyond Storage, and are not parts. `server.py` and the three deployment files are the setting, not parts; `tools/` holds tools.

## Run it

From this folder, with its own `.venv/` (`ollama` is only installed there):

```
.venv/bin/python -m server
```
