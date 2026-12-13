"""
A tool that checks a data folder: each project's log, replayed
(project/changes/replay.py), gives exactly the tree in its current.json
(workflow/docs/05-decisions.md #83). Reads through Storage.

Run from app/ to check every project under a data folder:
    python -m backend.seed.replay_check data
"""

import sys
from pathlib import Path

from backend.project.changes.replay import replay
from backend.project.node import nodes_of
from backend.storage import sandboxes
from backend.storage.project_persistence import (
    load_all_currents,
    load_current,
    load_project_events,
    record_project_id,
)


def mismatch(project_id: str) -> str | None:
    """Why replaying this project's log does not give its current.json,
    or None when it does. Reads the folder storage points at."""
    current = load_current(project_id)
    if current is None:
        return "no current.json"
    try:
        rebuilt = replay(load_project_events(project_id))
    except ValueError as err:
        return str(err)
    saved = nodes_of(current)
    return None if rebuilt == saved else "replayed tree differs from current.json"


def main(data_root: Path) -> int:
    """Print every project whose log does not replay to its current.json;
    1 if any, 0 if none."""
    problems = 0
    sandboxes.use_folder(data_root.resolve())
    try:
        for current in load_all_currents():
            project_id = record_project_id(current) or "(no project_id)"
            why = mismatch(project_id)
            if why:
                problems += 1
                print(f"  {project_id}: {why}")
    finally:
        sandboxes.use_folder(None)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1] if len(sys.argv) > 1 else "data")))
