# Record

A project's record: made, read, renamed, archived.

## What belongs here

- `resolver.py`: a project's history and current record by `project_id`, and every project's current record. Writes nothing.
- `lifecycle.py`: make a project (a name and an empty tree, held by an account), archive, restore and delete it; each is also a line in the account's log.
- `rename.py`: a new name for a project, saved as its own line.

What it needs: Storage (`doors/disk/project_persistence.py`, `doors/disk/accounts_persistence.py`), `node/`, and `desk/accounts/account_log.py`. What it gives: a project's records to the API, `timeline.py`, `chat/`, `desk/accounts/` and the seed tools.

## Rules

- Reading is `resolver.py`; `lifecycle.py` and `rename.py` write.
- Which account holds a project, and sending it to another, is `desk/accounts/project_account.py`, not here.
- Nothing here imports from `doors/browser/` or `doors/model/`.

## In the principle's words

A six relative to `center/`, the hall: held by it, and holding three threes, its files. `record/` and `accounts/` use each other (`lifecycle.py` writes the account log, `project_account.py` reads `resolver.py`): a relation across, not a part held twice.
