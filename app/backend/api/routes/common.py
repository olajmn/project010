"""
What every route file uses to answer: the error answer, and reading a
request's text and project.
"""

# Contents
#
# 1. Shared by the routes
#    - fail()
#    - text()
#    - clean()
#    - load_project()
#    - map_change()

from fastapi import HTTPException

from backend.api.answers_to_browser import project_view
from backend.api.request_bodies import TextBody
from backend.project.record.resolver import get_latest_for_project

# 1. Shared by the routes


def fail(status: int, message: str) -> HTTPException:
    """An error answer; raise it from a route."""
    return HTTPException(status, message)


def text(body: TextBody) -> str:
    """The body's non-empty `text`, or 400."""
    value = (body.text or "").strip()
    if not value:
        raise fail(400, "empty text")
    return value


def clean(raw) -> str | None:
    """A trimmed string, or None when missing or blank."""
    value = str(raw).strip() if raw else ""
    return value or None


def load_project(project_id: str) -> dict:
    """The project's latest record, or 404."""
    latest = get_latest_for_project(project_id)
    if latest is None:
        raise fail(404, "no such project")
    return latest


def map_change(change) -> dict:
    """Run one map edit and answer with the project. A ValueError (e.g.
    an unknown node id) becomes 422."""
    try:
        return project_view(change())
    except ValueError as e:
        raise fail(422, str(e)) from e
