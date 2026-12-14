# Tree

Every write to a project's tree. No model call.

## What belongs here

- `edit_map.py`: add, remove, move and rename a node, paste an outline, import a folder; each edit saved through `save_map_edit()` with its change record.
- `text_to_tree.py`: pasted text turned into a tree of labels. Writes nothing.
- `add_folder/`: one folder on disk turned into a tree: `rules.py` (what a walk may see), `walk.py` (the walk), `choose.py` (the macOS folder dialog).

What it needs: `node/` for a node's shape, `changes/records.py` for each change's record, Identity for new node ids, and Storage (`storage/project_persistence.py`). What it gives: the writes made by the API, `chat/commands/add.py`, `saved_trees/`, `changes/undo.py` and the seed build.

## Rules

- Every change to a tree's nodes goes through `edit_map.py`, and saves a change record.
- Nothing here imports from `backend/api/` or `backend/model/`.

## In the principle's words

A six relative to `backend/project/`, held by it. It holds two threes, `edit_map.py` and `text_to_tree.py`, and `add_folder/`, a six relative to `tree/` that holds three threes. `tree/` and `changes/` import each other, but no module imports itself back: a relation across, described in `changes/README.md`.
