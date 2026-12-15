"""
The routes for saved trees: listing them, saving a node's tree, inserting
one into a project, and deleting one.
"""

# Contents
#
# 1. Routes
#    - router
#    - get_saved_trees()
#    - post_save_tree()
#    - post_insert_tree()
#    - post_delete_saved_tree()

from typing import Annotated

from fastapi import APIRouter, Body

from backend.api.answers_to_browser import saved_tree_view
from backend.api.request_bodies import InsertTree
from backend.api.routes.common import clean, fail, load_project, map_change
from backend.project.saved_trees import (
    insert_saved_tree,
    remove_saved_tree,
    save_tree_from_node,
    saved_trees_for,
)

# 1. Routes

router = APIRouter()


@router.get("/api/projects/{project_id}/saved-trees")
def get_saved_trees(project_id: str) -> list:
    return [saved_tree_view(t) for t in saved_trees_for(load_project(project_id))]


@router.post("/api/projects/{project_id}/map/{node_id}/save-tree")
def post_save_tree(project_id: str, node_id: str) -> dict:
    """This node and everything under it, as structure."""
    latest = load_project(project_id)
    try:
        return saved_tree_view(save_tree_from_node(latest, node_id))
    except ValueError as e:
        raise fail(422, str(e)) from e


@router.post("/api/projects/{project_id}/map/insert-tree")
def post_insert_tree(
    project_id: str, body: Annotated[InsertTree, Body(default_factory=InsertTree)]
) -> dict:
    """A saved tree becomes new nodes (fresh ids)."""
    latest = load_project(project_id)
    return map_change(
        lambda: insert_saved_tree(
            latest,
            body.tree_id or "",
            clean(body.parent_id),
        )
    )


@router.post("/api/projects/{project_id}/saved-trees/{tree_id}/delete")
def post_delete_saved_tree(project_id: str, tree_id: str) -> dict:
    """Only a tree of the project's own account can be deleted."""
    latest = load_project(project_id)
    try:
        return saved_tree_view(remove_saved_tree(latest, tree_id))
    except ValueError as e:
        raise fail(404, str(e)) from e
