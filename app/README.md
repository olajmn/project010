# app

The application: a Python backend that keeps each project as a persistent tree of parts, and the TypeScript UI that shows it, with the files that start it locally and run it as the public demo. Built toward `workflow/docs/03-architecture.md`; what runs today is in `workflow/docs/04-current-state.md`.

## What belongs here

- `backend/`: the Python package: the hall and its three porticos, API, Storage and Model (its parts: `workflow/docs/03-architecture.md` § 1).
- `ui/`: the pages in the browser, built to `ui/dist/` (`ui/README.md`).
- `data/`: the projects, as plain JSON; git-ignored, never in the demo's image.
- `demo_seed/`: the data every demo visitor starts with, built by `backend/seed/build.py`.
- `server.py`: starts the process and picks its host.
- `Dockerfile`, `.dockerignore`, `fly.toml`: build and run the public demo (`workflow/docs/demo.md`). They sit at this folder's root because Docker and Fly.io read them from the root of the build context, which is `app/`.
- `pyproject.toml`, `requirements.txt`, `.venv/`: the settings for pytest, Ruff and mypy, the dependencies, and the local environment (git-ignored).

What it needs: Python 3.14 and Node.js, and a language model through Ollama locally or OpenRouter in the demo. What it gives: the app at http://localhost:8000/, or the demo at https://demo-one.fly.dev.

## Rules

- Everything the application needs lives here, not at the repository root: its own `.venv/`, `requirements.txt` and `data/` (`workflow/CONVENTIONS.md` § Project structure).
- Scripts run from this folder with `-m`, since `backend/` is a package: `.venv/bin/python -m server`.
- The backend does not import the UI, and the UI reaches the backend only through the API.
- `data/` is never committed and never copied into the demo's image (`.dockerignore`).

## In the principle's words

`app/` is held by the repository, beside `workflow/`, which serves the work on it and is not part of it. Relative to itself it is a nine: it holds `backend/` and `ui/` as sixes, each a nine relative to itself (`workflow/docs/03-architecture.md` § 1, `ui/README.md`). `data/` and `demo_seed/` lie beyond Storage, and are not parts. `server.py` and the three deployment files are the setting, not parts; `backend/seed/` holds tools.

## Run it

From this folder, with its own `.venv/` (`ollama` is only installed there):

```
.venv/bin/python -m server
```
