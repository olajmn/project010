# Changes

Every map edit as a full record of what it did, kept in the project's log, so the log can be replayed, an edit reversed, and the chat told what happened (`workflow/docs/05-decisions.md` #80).

## What belongs here

- `records.py`: the shape of one change record, and its reverse and repeat.
- `replay.py`: a log rebuilt into its tree, one change at a time.
- `undo.py`: undo and redo: which change, read from the log as a stack, and that change saved as a new record (#84).
- `describe.py`: each change as a line the chat's model reads.

What it needs: `node/`, Identity for change ids, Storage (`storage/project_persistence.py`) for the log, and `tree/edit_map.py` to save an undo or redo. What it gives: the records `tree/` writes, the replay the seed check runs, undo and redo and their state to the API, and the lines `current_state/` shows.

## Rules

- Nothing in the log is erased: an undo is a new record (`undoes`), and so is a redo (`redoes`).
- Nothing here imports from `backend/api/` or `backend/model/`.

## In the principle's words

A six relative to `backend/project/`, held by it, and holding four threes, its files. `changes/` and `tree/` import each other (`tree/edit_map.py` writes `records.py`'s records, `undo.py` saves through `save_map_edit()`), but no module imports itself back: a relation across, not a part held twice.
