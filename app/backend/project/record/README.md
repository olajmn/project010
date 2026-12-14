# Record

A project's record: made, read, renamed, archived.

## What belongs here

- `resolver.py`: a project's history and current record by `project_id`, and every project's current record. Writes nothing.
- `lifecycle.py`: make a project (a name and an empty tree, held by an account), archive, restore and delete it; each is also a line in the account's log.
- `rename.py`: a new name for a project, saved as its own line.

What it needs: Storage (`storage/project_persistence.py`, `storage/accounts_persistence.py`), `node/`, and `accounts/account_log.py`. What it gives: a project's records to the API, `timeline.py`, `chat/`, `accounts/` and the seed tools.

## Rules

- Reading is `resolver.py`; `lifecycle.py` and `rename.py` write.
- Which account holds a project, and sending it to another, is `accounts/project_account.py`, not here.
- Nothing here imports from `backend/api/` or `backend/model/`.

## In the principle's words

A six relative to `backend/project/`, the hall: held by it, and holding three threes, its files. `record/` and `accounts/` use each other (`lifecycle.py` writes the account log, `project_account.py` reads `resolver.py`): a relation across, not a part held twice.
