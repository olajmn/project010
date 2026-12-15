"""
Accounts — data/accounts.json. An account's id comes from
backend/identity/.

Project current + events live in project_persistence.py. Shared roots
(DATA_DIR, …) live in paths.py, the time in clock.py.

An account is a plain {id, text, created_at} record — no history of
its own here; what it has had is its log (account_log_persistence.py).
Every project is held by one, via account_id. Archiving mutates the
account record in place; its projects stay held by it.

Every record also carries a stub user_id (DEFAULT_USER_ID) — the
operator of this app, not the multi-account filter.

Permanent delete leaves a tombstone ({id, user_id, deleted, deleted_at})
so the deletion stays on record. Refusing to delete an account that still
holds projects is the caller's (project/accounts/accounts.py).
Tombstones are invisible to every other function here.
"""

# Contents
#
# 1. Accounts (accounts.json)
#    - _accounts_file()
#    - _load_all_accounts()
#    - _save_all_accounts()
#    - _live()
#    - save_account()
#    - load_accounts()
#    - get_account()
#    - rename_account()
#    - archive_account()
#    - restore_account()
#    - delete_account()

from pathlib import Path

from backend.identity import new_account_id
from backend.storage.clock import now_utc
from backend.storage.json_file import read_json, write_json
from backend.storage.paths import DEFAULT_USER_ID, data_dir

# ============================================================
# 1. Accounts (accounts.json)
# ============================================================


def _accounts_file() -> Path:
    """accounts.json under data/, or under the visitor's demo sandbox
    (paths.data_dir())."""
    return data_dir() / "accounts.json"


def _load_all_accounts() -> list[dict]:
    """Read every saved account (tombstones included)."""
    path = _accounts_file()
    if not path.exists():
        return []
    accounts: list[dict] = read_json(path)
    return accounts


def _save_all_accounts(accounts: list[dict]) -> None:
    """Write the full list of accounts."""
    write_json(_accounts_file(), accounts)


def _live(accounts: list[dict]) -> list[dict]:
    """Accounts minus delete tombstones."""
    return [a for a in accounts if not a.get("deleted")]


def save_account(text: str) -> dict:
    """
    Create an account and persist it — a tenant slot that holds
    projects via their account_id.

    No history, no revisions: a single mutable fact, not a chain.

    Returns the record that was saved.
    """
    accounts = _load_all_accounts()
    record = {
        "id": new_account_id(),
        "user_id": DEFAULT_USER_ID,
        "text": text,
        "created_at": now_utc(),
    }
    accounts.append(record)
    _save_all_accounts(accounts)
    return record


def load_accounts() -> list[dict]:
    """Return every saved account, oldest first."""
    return _live(_load_all_accounts())


def get_account(account_id: str) -> dict | None:
    """Return the account with this id, or None if missing."""
    for account in _live(_load_all_accounts()):
        if account["id"] == account_id:
            return account
    return None


def rename_account(account_id: str, text: str) -> dict | None:
    """
    Set the display label on an account. Empty / whitespace becomes
    the default "user" so the UI falls back to account <short id>. Returns the
    record, or None if id doesn't resolve. Archived accounts can still be
    renamed (label only).
    """
    label = (text or "").strip() or "user"
    accounts = _load_all_accounts()
    for account in _live(accounts):
        if account["id"] == account_id:
            account["text"] = label
            _save_all_accounts(accounts)
            return account
    return None


def archive_account(account_id: str) -> dict | None:
    """
    Mark an account as archived. Mutates the existing record in
    place. Returns the record, or None if id doesn't resolve. Archiving
    an already-archived account is a no-op.

    Never touches project files — a project's account_id is left as-is.
    """
    accounts = _load_all_accounts()
    for account in _live(accounts):
        if account["id"] == account_id:
            if account.get("archived"):
                return account
            account["archived"] = True
            account["archived_at"] = now_utc()
            _save_all_accounts(accounts)
            return account
    return None


def restore_account(account_id: str) -> dict | None:
    """Clear archived on an account. No-op if already live. None if missing."""
    accounts = _load_all_accounts()
    for account in _live(accounts):
        if account["id"] == account_id:
            if not account.get("archived"):
                return account
            account.pop("archived", None)
            account.pop("archived_at", None)
            _save_all_accounts(accounts)
            return account
    return None


def delete_account(account_id: str) -> dict | None:
    """Replace an account with a tombstone (see module docstring).
    Returns the record as it was before deletion, or None if id doesn't
    resolve. Does not touch project files."""
    accounts = _load_all_accounts()
    for i, account in enumerate(accounts):
        if account["id"] == account_id and not account.get("deleted"):
            accounts[i] = {
                "id": account["id"],
                "user_id": account.get("user_id", DEFAULT_USER_ID),
                "deleted": True,
                "deleted_at": now_utc(),
            }
            _save_all_accounts(accounts)
            return account
    return None
