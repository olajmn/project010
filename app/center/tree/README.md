# Tree

Every write to a project's tree. No model call.

## What belongs here

- `edit_map.py`: add, remove, move and rename a node, paste an outline, import a folder's forest (walked by `doors/folders/`); each edit saved through `save_map_edit()` with its change record.

What it needs: `node/` for a node's shape, `changes/records.py` for each change's record, `faculties/tree_text/text_to_tree.py` for a pasted outline, Identity for new node ids, and Storage (`doors/disk/project_persistence.py`). What it gives: the writes made by the API, `chat/commands/add.py`, `saved_trees/`, `changes/undo.py` and the seed build.

## Rules

- Every change to a tree's nodes goes through `edit_map.py`, and saves a change record.
- Nothing here imports from `doors/browser/` or `doors/model/`, or reads the disk outside Storage.

## In the principle's words

A six relative to `center/`, held by it. It holds one three, `edit_map.py`. `tree/` and `changes/` import each other, but no module imports itself back: a relation across, described in `changes/README.md`.
