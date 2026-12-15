# Storage

The way in to `data/`: every record the hall keeps is saved and read here, as JSON files. What a record means is the hall's; Storage does not interpret it.

## What belongs here

One file for each kind of record:

- `project_persistence.py`: a project, `data/projects/{id}/current.json` and its log, `events.jsonl`.
- `accounts_persistence.py`: the accounts, `data/accounts.json`.
- `account_log_persistence.py`: an account's own log, `data/accounts/{account_id}/events.jsonl`.
- `saved_trees_persistence.py`: saved trees, `data/saved_trees.json`.

What they share: `paths.py`, the data folder's roots; `json_file.py`, whole JSON files, rewritten through a temporary file; and `jsonl.py`, the log files, one JSON object per line, appended and never rewritten.

The setting the hall runs in: `sandboxes.py`, which folder is used (`data/`, a demo visitor's sandbox, or a folder a tool chose) (`workflow/docs/05-decisions.md` #98). The time every save is stamped with is `faculties/clock.py` (#101).

What it needs: Identity for a new project's or account's id, and the disk. What it gives: the hall's records, saved and read.

## Rules

- Nothing here imports the API; it imports only `center/identity/` and `faculties/clock.py`.
- Every file under `data/` is written here and nowhere else.

## In the principle's words

- **Word:** a portico
- **Relative to:** `doors/`, where it is a six
- **Test:** `data/` reaches the hall only through it (A portico)
- **Held by:** `doors/`
- **Holds:** its files, as threes
