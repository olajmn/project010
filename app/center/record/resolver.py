"""
Reads a project's log and current record, and every project's current
record, through project_persistence; writes nothing.

A project's id is made in center/identity/ when it is first saved
(project_persistence.save_project()); identity is that id, not the
project's display name (workflow/docs/05-decisions.md #81).
"""

# Contents
#
# 1. Reading records
#    - created_at_key()
#    - get_history_for_project()
#    - get_latest_for_project()
#    - get_latest_for_all_projects()

from datetime import datetime

from doors.disk.project_persistence import (
    load_all_currents,
    load_current,
    load_project_events,
)

# 1. Reading records


def created_at_key(record: dict) -> datetime:
    """A record's `created_at` as a datetime, to sort by. Every record
    holds UTC with its offset (clock.now_utc()). Public because
    doors/browser/answers_to_browser.py sorts by it."""
    return datetime.fromisoformat(record["created_at"])


def get_history_for_project(project_id: str) -> list[dict]:
    """
    Return every line of one project's log, oldest first
    (data/projects/{id}/events.jsonl).
    """
    return load_project_events(project_id)


def get_latest_for_project(project_id: str) -> dict | None:
    """Return one project's current record, or None."""
    return load_current(project_id)


def get_latest_for_all_projects() -> list[dict]:
    """
    Return the current record of every project - one project, one
    record.
    """
    return load_all_currents()
