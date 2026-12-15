"""
The routes for a project's record: listing projects, creating, renaming,
laying away, restoring and deleting one, and its timeline.
"""

# Contents
#
# 1. Routes
#    - router
#    - get_projects()
#    - get_archived_projects()
#    - get_timeline()
#    - post_create_project()
#    - post_rename_project()
#    - post_cancel_project()
#    - post_restore_project()
#    - post_delete_project()

from typing import Annotated

from fastapi import APIRouter, Body

from backend.api.answers_to_browser import (
    active_projects,
    archived_projects,
    project_view,
)
from backend.api.request_bodies import CreateProject, TextBody
from backend.api.routes.common import fail, load_project, text
from backend.project.record.lifecycle import (
    cancel_project,
    create_project,
    delete_project,
    restore_project,
)
from backend.project.record.rename import rename_project
from backend.project.timeline import project_timeline

# 1. Routes

router = APIRouter()


@router.get("/api/projects")
def get_projects() -> list:
    return [project_view(r) for r in active_projects()]


@router.get("/api/projects/archived")
def get_archived_projects() -> list:
    return [project_view(r) for r in archived_projects()]


@router.get("/api/projects/{project_id}/timeline")
def get_timeline(project_id: str) -> list:
    """Everything that happened in one project, oldest first."""
    load_project(project_id)
    return project_timeline(project_id)


@router.post("/api/projects")
def post_create_project(
    body: Annotated[CreateProject, Body(default_factory=CreateProject)],
) -> dict:
    # Empty text is allowed: create_project() picks `New project N`.
    record = create_project((body.text or "").strip(), body.account_id or "")
    if record is None:
        raise fail(404, "no such account")
    return project_view(record)


@router.post("/api/projects/{project_id}/name")
def post_rename_project(
    project_id: str, body: Annotated[TextBody, Body(default_factory=TextBody)]
) -> dict:
    record = rename_project(project_id, text(body))
    if record is None:
        raise fail(404, "no such project")
    return project_view(record)


@router.post("/api/projects/{project_id}/cancel")
def post_cancel_project(project_id: str) -> dict:
    record = cancel_project(project_id)
    if record is None:
        raise fail(404, "no such project")
    return project_view(record)


@router.post("/api/projects/{project_id}/restore")
def post_restore_project(project_id: str) -> dict:
    record = restore_project(project_id)
    if record is None:
        raise fail(404, "no such project")
    return project_view(record)


@router.post("/api/projects/{project_id}/delete")
def post_delete_project(project_id: str) -> dict:
    if not delete_project(project_id):
        raise fail(404, "no such project")
    return {"ok": True, "project_id": project_id}
