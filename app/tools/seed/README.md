# Seed

Tools that build and check a data folder, run by hand from `app/`.

## What belongs here

- `build.py` builds the demo's data (`app/demo_seed/`) from the written history in `story.py`, by running each action through the hall's own functions with a clock set to the action's time (`workflow/docs/05-decisions.md` #83).
- `replay_check.py` checks that each project's log, replayed, gives exactly the tree in its `current.json`. The build runs it on each project it makes, and `workflow/tools/project_check.py` runs it on `data/` and `demo_seed/`.

What they need: the hall (`backend/project/`) for every read and write, and Storage (`backend/storage/`) only for the setting they run in: the folder storage uses (`use_folder()` in `storage/sandboxes.py`) and, for the build, the clock every reader reads (`use()` in `storage/clock.py`), whose `as_text()` also writes a chat message's own time. What they give: a data folder, and a report on one.

## Rules

- Every read and write goes through the hall, so a record is saved exactly as in use.
- Nothing here reads or writes a record in a data folder itself. The build only moves the finished folder into place.
- Nothing in the backend imports from here.

## In the principle's words

The folder is a tool: it serves the work on the backend and is not part of it (`workflow/docs/03-architecture.md` § 1). It is held by no part of the backend, and holds two tools, `build.py` (with its `story.py`) and `replay_check.py`.
