"""
The routes for a project's changes: undo and redo of map changes.
"""

# Contents
#
# 1. Routes
#    - router
#    - post_undo()
#    - post_redo()

from typing import Annotated

from fastapi import APIRouter, Body

from backend.api.request_bodies import UndoRedo
from backend.api.routes.common import load_project, map_change
from backend.project.changes.undo import redo_map_change, undo_map_change

# 1. Routes

router = APIRouter()


@router.post("/api/projects/{project_id}/undo")
def post_undo(
    project_id: str, body: Annotated[UndoRedo, Body(default_factory=UndoRedo)]
) -> dict:
    """Reverse the latest map change made since the page opened the project."""
    latest = load_project(project_id)
    return map_change(lambda: undo_map_change(latest, body.since))


@router.post("/api/projects/{project_id}/redo")
def post_redo(
    project_id: str, body: Annotated[UndoRedo, Body(default_factory=UndoRedo)]
) -> dict:
    """Do again the latest change undone since the page opened the project."""
    latest = load_project(project_id)
    return map_change(lambda: redo_map_change(latest, body.since))
