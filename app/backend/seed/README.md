# Seed

Tools that build and check a data folder, run by hand from `app/`.

## What belongs here

- `build.py` builds the demo's data (`app/demo_seed/`) from the written history in `story.py`, by running each action through the hall's own functions with a clock set to the action's time (`workflow/docs/05-decisions.md` #83).
- `replay_check.py` checks that each project's log, replayed, gives exactly the tree in its `current.json`. The build runs it on each project it makes, and `workflow/tools/project_check.py` runs it on `data/` and `demo_seed/`.

What they need: the hall (`backend/project/`) for every change to a project, and Storage (`backend/storage/`) for what the hall has no code for: saving the account, reading a project back, and pointing storage at the folder they work on (`use_folder()` in `storage/sandboxes.py`). What they give: a data folder, and a report on one.

## Rules

- A change to a project goes through the hall, so it is saved exactly as in use.
- Nothing here reads or writes a record in a data folder itself; that goes through Storage. The build only moves the finished folder into place.
- Nothing in the backend imports from here.

## In the principle's words

The folder is a tool: it serves the work on the backend and is not part of it (`workflow/docs/03-architecture.md` § 1). It is held by no part of the backend, and holds two tools, `build.py` (with its `story.py`) and `replay_check.py`.
