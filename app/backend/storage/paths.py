"""
Shared on-disk roots for storage.

Projects, accounts, each account's log and the saved trees all live
under DATA_DIR, each read and written by its own module. Paths and the
stub operator id live here so none of them needs another for them.
"""

from pathlib import Path

from backend.storage import sandboxes

DATA_DIR = Path(__file__).parent.parent.parent / "data"

# The only stub operator user_id that exists today (auth deferred).
# Not the simulated multi-user filter — that is account_id on projects.
DEFAULT_USER_ID = 1


def data_dir() -> Path:
    """data/, or the visitor's sandbox while a public-demo request runs
    (sandboxes.py)."""
    return sandboxes.current() or DATA_DIR


def ensure_data_dir() -> None:
    """Create data/ (or the sandbox) if it doesn't exist yet. Safe to
    call repeatedly."""
    data_dir().mkdir(exist_ok=True)
