"""Save a node's subtree as structure, list an account's saved trees,
insert one under a node, delete one. No model call.

Storage is backend/storage/saved_trees_persistence.py; inserting goes
through edit_map.import_map_outline(), the same path as Paste, so
fresh ids and sibling-label numbering come from there.
"""

# Contents
#
# 1. Saved trees
#    - save_tree_from_node()
#    - saved_trees_for()
#    - _own_tree()
#    - insert_saved_tree()
#    - remove_saved_tree()

from backend.project.node import find_node, nodes_of, structure_of
from backend.project.tree.edit_map import import_map_outline
from backend.storage.saved_trees_persistence import (
    add_saved_tree,
    delete_saved_tree,
    get_saved_tree,
    load_saved_trees,
)

# 1. Saved trees


def save_tree_from_node(latest: dict, node_id: str) -> dict:
    """Store `node_id` and everything under it in the project's account
    library, named after the node. Saving the same node twice makes two
    saved trees: each is a snapshot, not a link."""
    node = find_node(nodes_of(latest), node_id)
    if node is None:
        raise ValueError(f"node not found: {node_id}")
    tree = structure_of(node)
    return add_saved_tree(
        tree["label"],
        tree,
        latest.get("account_id"),
        source={"project_id": latest["project_id"], "node_id": node_id},
    )


def saved_trees_for(latest: dict) -> list[dict]:
    """The saved trees of this project's account, newest first."""
    account = latest.get("account_id")
    mine = [t for t in load_saved_trees() if t.get("account_id") == account]
    return list(reversed(mine))


def _own_tree(latest: dict, tree_id: str) -> dict:
    """The saved tree, if it is in this project's account library;
    a tree of another account is reported as not found."""
    saved = get_saved_tree(tree_id)
    if saved is None or saved.get("account_id") != latest.get("account_id"):
        raise ValueError(f"saved tree not found: {tree_id}")
    return saved


def insert_saved_tree(latest: dict, tree_id: str, parent_id: str | None) -> dict:
    """Insert a saved tree under `parent_id` (or at the top level) as new
    nodes and return the saved project record. Only the project's own
    account library can be used."""
    saved = _own_tree(latest, tree_id)
    return import_map_outline(
        latest,
        parent_id=parent_id,
        forest=[saved["tree"]],
        event="tree_inserted",
    )


def remove_saved_tree(latest: dict, tree_id: str) -> dict:
    """Delete a saved tree from this project's account library and return
    it. Only the project's own account library can be used."""
    _own_tree(latest, tree_id)
    removed = delete_saved_tree(tree_id)
    if removed is None:
        raise ValueError(f"saved tree not found: {tree_id}")
    return removed
