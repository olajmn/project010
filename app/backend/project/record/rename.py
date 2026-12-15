"""
Rename a project. Identity stays project_id; only the display name changes.

A rename is saved as its own line (event "renamed"), so the project's
timeline keeps every name it has had. The chat does not show it.
"""

# Contents
#
# 1. Renaming
#    - rename_project()

from backend.project.node import nodes_of
from backend.project.record.resolver import get_latest_for_project
from backend.storage.project_persistence import save_project

# 1. Renaming


def rename_project(project_id: str, name: str) -> dict | None:
    """The saved rename line, the unchanged latest line when the name is
    the same, or None for empty text or an unknown project."""
    label = name.strip()
    if not label:
        return None
    latest = get_latest_for_project(project_id)
    if latest is None:
        return None
    old = latest.get("name") or ""
    if old == label:
        return latest
    return save_project(
        label,
        nodes_of(latest),
        feedback=f"Renamed: {old} → {label}",
        project_id=latest["project_id"],
        account_id=latest.get("account_id"),
        event="renamed",
    )
