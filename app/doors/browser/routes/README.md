# Routes

The HTTP routes, one file per part of the hall (`center/`) they call.

## What belongs here

- `record.py`: projects: list, create, rename, lay away, restore, delete, timeline.
- `tree.py`: a project's tree: node edits, the outline preview, Add folder.
- `changes.py`: undo and redo.
- `saved_trees.py`: saved trees: list, save, insert, delete.
- `chat.py`: one chat message.
- `accounts.py`: accounts, and which account holds a project.
- `setting.py`: the demo session, the model, and the folder dialog: the setting, not the hall.
- `common.py`: `fail()` and the request readers the route files share.

What it needs: the hall, `request_bodies.py` for each body's shape, and `answers_to_browser.py` for each answer. What it gives: one router per file, which `app.py` includes.

## Rules

- A route only reads the request, calls the hall, and answers (`workflow/docs/03-architecture.md` § 4).
- A new route goes in the file of the part of the hall it calls; a new part of the hall gets a new file here and in `app/screen/ui/src/api/`.

## In the principle's words

- **Word:** a six
- **Relative to:** `doors/browser/`
- **Test:** the files it holds are made and checked without it (Six)
- **Held by:** `doors/browser/`
- **Holds:** its files, as threes
