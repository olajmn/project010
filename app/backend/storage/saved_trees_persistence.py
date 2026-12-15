"""
Saved trees — data/saved_trees.json.

A per-account library of structures (see project/saved_trees/). Plain
records, no history: {id, name, account_id, saved_at, source, tree}.

Tree ids (`t1`, `t2`, …) are never reused: the file keeps an `id_hi`
high-water mark, so a deleted tree's id stays retired. (Node ids are a
different kind: random, from backend/identity/.)
"""

# Contents
#
# 1. File
#    - _saved_trees_file()
#    - _load()
#    - _save()
#
# 2. Records
#    - add_saved_tree()
#    - load_saved_trees()
#    - get_saved_tree()
#    - delete_saved_tree()

from pathlib import Path

from backend.storage.clock import now_utc
from backend.storage.json_file import read_json, write_json
from backend.storage.paths import data_dir

# ============================================================
# 1. File
# ============================================================


def _saved_trees_file() -> Path:
    """saved_trees.json under data/, or under the visitor's demo sandbox
    (paths.data_dir())."""
    return data_dir() / "saved_trees.json"


def _load() -> dict:
    """{"id_hi": int, "trees": [...]}; empty library if no file yet."""
    path = _saved_trees_file()
    if not path.exists():
        return {"id_hi": 0, "trees": []}
    data: dict = read_json(path)
    data.setdefault("id_hi", 0)
    data.setdefault("trees", [])
    return data


def _save(data: dict) -> None:
    """Write the whole library."""
    write_json(_saved_trees_file(), data)


# ============================================================
# 2. Records
# ============================================================


def add_saved_tree(
    name: str,
    tree: dict,
    account_id: str | None,
    source: dict | None = None,
) -> dict:
    """Store one structure and return its record. `source` records
    where it was saved from ({project_id, node_id}); nothing links
    back to it."""
    data = _load()
    data["id_hi"] += 1
    record = {
        "id": f"t{data['id_hi']}",
        "name": name,
        "account_id": account_id,
        "saved_at": now_utc(),
        "source": source or {},
        "tree": tree,
    }
    data["trees"].append(record)
    _save(data)
    return record


def load_saved_trees() -> list[dict]:
    """Every saved tree, oldest first."""
    return _load()["trees"]


def get_saved_tree(tree_id: str) -> dict | None:
    """One saved structure by id, of any account; None when there is none."""
    return next((t for t in load_saved_trees() if t["id"] == tree_id), None)


def delete_saved_tree(tree_id: str) -> dict | None:
    """Remove one tree; returns it, or None if missing. `id_hi` is
    untouched, so the id is not handed out again."""
    data = _load()
    for i, tree in enumerate(data["trees"]):
        if tree["id"] == tree_id:
            del data["trees"][i]
            _save(data)
            return tree
    return None
