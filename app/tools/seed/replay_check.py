"""
A tool that checks a data folder: each project's log, replayed
(project/changes/replay.py), gives exactly the tree in its current.json
(workflow/docs/05-decisions.md #83). Reads through the hall.

Run from app/ to check every project under a data folder:
    python -m backend.seed.replay_check data
"""

# Contents
#
# 1. The check
#    - mismatch()
#
# 2. Entry point
#    - main()

import sys
from pathlib import Path

from backend.project.changes.replay import replay
from backend.project.node import nodes_of
from backend.project.record.resolver import (
    get_history_for_project,
    get_latest_for_all_projects,
    get_latest_for_project,
)
from backend.storage import sandboxes

# 1. The check


def mismatch(project_id: str) -> str | None:
    """Why replaying this project's log does not give its current.json,
    or None when it does. Reads the folder storage points at."""
    current = get_latest_for_project(project_id)
    if current is None:
        return "no current.json"
    try:
        rebuilt = replay(get_history_for_project(project_id))
    except ValueError as err:
        return str(err)
    saved = nodes_of(current)
    return None if rebuilt == saved else "replayed tree differs from current.json"


# 2. Entry point


def main(data_root: Path) -> int:
    """Print every project whose log does not replay to its current.json;
    1 if any, 0 if none."""
    problems = 0
    sandboxes.use_folder(data_root.resolve())
    try:
        for current in get_latest_for_all_projects():
            project_id = current.get("project_id") or "(no project_id)"
            why = mismatch(project_id)
            if why:
                problems += 1
                print(f"  {project_id}: {why}")
    finally:
        sandboxes.use_folder(None)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1] if len(sys.argv) > 1 else "data")))
