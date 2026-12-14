# Project

The hall: a project kept as a persistent tree of parts, which can be read and changed (`workflow/docs/03-architecture.md` § 1).

## What belongs here

- `node/`: what one node is, and the tree as text.
- `tree/`: every write to a project's tree.
- `changes/`: each edit as a full record in the project's log; replay, undo and redo.
- `record/`: a project's record: made, read, renamed, archived.
- `accounts/`: the holders of projects, and each account's own log.
- `chat/`: a chat turn, what the model is sent, the slash commands, and the saved chat as a thread.
- `saved_trees/`: a branch saved as structure and inserted again.
- `current_state/`: the Current state summary, for the page and the model.
- `timeline.py`: a project's history, read from its log.

What it needs: Storage for every record, Model for a chat reply (`chat/`, the only user: `reply.py` sends, `conversation.py` reads the size limits), and Identity for new ids. What it gives: everything the API and the seed tools do to a project.

## Rules

- Folders are named for what they do, not for the screen that shows them; the UI's `panes/` keeps the screen's names.
- Every change to a tree's nodes goes through `tree/edit_map.py`.
- Nothing here imports from `backend/api/` or `backend/seed/`.

## In the principle's words

The hall, a six relative to `app/backend/`. Relative to itself it is the nine: it holds eight sixes, its folders, and reaches their files through them. `timeline.py` is a three it holds directly, which the Nine test does not allow; it stays (`TODO.md` 91). Where folders use each other (`tree/` and `changes/`, `record/` and `accounts/`, `chat/` with `tree/` and `record/`), it is a relation across, not a part held twice.
