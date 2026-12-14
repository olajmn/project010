# Accounts

The holders of projects. Every project is held by one account (`workflow/docs/05-decisions.md` #89), and an account keeps its own log of the projects it has had (#90).

## What belongs here

- `accounts.py`: make, list, read, rename, archive, restore and delete an account. Deleting is refused while the account holds a project, archived or not (`StillHoldsProjects`), and erases the account's log with it.
- `account_log.py`: an account's own log, one line each time a project it holds is made, archived, restored, deleted, sent or received.
- `project_account.py`: which account holds a project, sending a project to another account, and whether an account still holds any.

What it needs: Storage (`storage/accounts_persistence.py`, `storage/account_log_persistence.py`, `storage/project_persistence.py`) and the project records in `panes/create/resolver.py`. What it gives: the API's account routes, the account log that `panes/create/lifecycle.py` writes to, and the account a seed build makes.

## Rules

- The API and the tools reach accounts only through this folder, never through `storage/accounts_persistence.py` directly.
- What happens inside a project is that project's log, not the account's.
- Nothing here imports from `backend/api/` or `backend/model/`.

## In the principle's words

A six relative to `backend/project/`, the hall: one of its parts, held by it, and holding three threes, its files. `project_account.py` uses `panes/create/resolver.py`, a relation across, not a part held twice.
