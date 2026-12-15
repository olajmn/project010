"""
Accounts: make, list, read, rename, archive, restore and delete the
holders of projects. Where they are kept is
storage/accounts_persistence.py; their log is account_log.py.
"""

# Contents
#
# 1. Reading
#    - load_accounts()
#    - get_account()
#
# 2. Writing
#    - create_account()
#    - rename_account()
#    - archive_account()
#    - restore_account()
#
# 3. Deleting
#    - StillHoldsProjects
#    - delete_account()

from backend.project.accounts.project_account import holds_projects
from backend.storage import accounts_persistence as store
from backend.storage.account_log_persistence import delete_account_log

# ============================================================
# 1. Reading
# ============================================================


def load_accounts() -> list[dict]:
    """Every account, oldest first; deleted ones are left out."""
    return store.load_accounts()


def get_account(account_id: str) -> dict | None:
    return store.get_account(account_id)


# ============================================================
# 2. Writing
# ============================================================


def create_account(text: str) -> dict:
    return store.save_account(text)


def rename_account(account_id: str, text: str) -> dict | None:
    """The renamed account, or None if there is none with this id."""
    return store.rename_account(account_id, text)


def archive_account(account_id: str) -> dict | None:
    """The account laid away with its projects, or None if missing."""
    return store.archive_account(account_id)


def restore_account(account_id: str) -> dict | None:
    return store.restore_account(account_id)


# ============================================================
# 3. Deleting
# ============================================================


class StillHoldsProjects(Exception):
    """An account that holds projects cannot be deleted: they would be
    held by nothing."""


def delete_account(account_id: str) -> dict | None:
    """Delete the account for good, and its log with it. Returns the
    account as it was, or None if missing; raises StillHoldsProjects
    while it holds any project, archived or not."""
    if holds_projects(account_id):
        raise StillHoldsProjects(account_id)
    deleted = store.delete_account(account_id)
    if deleted is not None:
        delete_account_log(account_id)
    return deleted
