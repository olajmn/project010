"""
Whole JSON files, read in one piece and rewritten in one piece. A
project's current record (project_persistence.py), the accounts
(accounts_persistence.py) and the saved trees
(saved_trees_persistence.py) are kept this way.
"""

# Contents
#
# 1. JSON files
#    - read_json()
#    - write_json()

import json
from pathlib import Path
from typing import Any

# ============================================================
# 1. JSON files
# ============================================================


def read_json(path: Path) -> Any:
    """The file's JSON value. The caller checks that the file exists."""
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        raise RuntimeError(
            f"{path} is corrupted and can't be read as JSON ({e}). "
            "It may have been interrupted mid-write. Restore it from a "
            "backup or fix it by hand before continuing."
        ) from e


def write_json(path: Path, data: Any) -> None:
    """Replace the file with `data`, making its folder if needed. It is
    written to a temporary file first, so an interrupted write leaves
    the old file whole."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    tmp.replace(path)
