# Folder

A folder on the server's machine, read for Add folder. No model call.

## What belongs here

- `choose.py`: the macOS folder dialog, run in the server process, which can see a real path; the page cannot.
- `walk.py`: one folder walked into a forest of names and paths (`label`, `path`, `children`).
- `rules.py`: what a walk leaves out, and how many nodes it may make.

What it needs: the disk and, for the dialog, macOS (`osascript`). What it gives: `choose_folder()` to `routes/setting.py`, and `folder_tree()` to `routes/tree.py`, which hands the forest to `import_map_folder()` in `project/tree/edit_map.py`.

## Rules

- Nothing here imports the hall (`backend/project/`), and nothing in the hall imports this folder: the hall gets plain data.
- In the public demo both routes are blocked (`api/demo/check.py`), since they reach the server's own disk.

## In the principle's words

A six relative to `backend/api/`, held by it. It holds three threes, `choose.py`, `walk.py` and `rules.py`. Which machine the server runs on, and what is on its disk, is the setting the hall runs in, not part of the hall (The front); the folder reaches the hall only through the API portico (A portico). `workflow/docs/05-decisions.md` #102.
