"""
The routes that tell the page its setting: whether it runs as the public
demo, and which model answers. Not the hall's; read from api/demo/ and
model/client.py (workflow/docs/03-architecture.md § 1).
"""

from fastapi import APIRouter

from backend.api import demo
from backend.api.answers_to_browser import active_projects
from backend.model.client import MODEL_IN_USE, PROVIDER, TEMPERATURE

router = APIRouter()


@router.get("/api/session")
def get_session() -> dict:
    return {
        "demo": demo.ENABLED,
        "map_start_depth": demo.MAP_START_DEPTH if demo.ENABLED else None,
        "start_project_id": _start_project_id() if demo.ENABLED else None,
    }


def _start_project_id() -> str | None:
    """The id of the demo's start project (DEMO_START_PROJECT, a name) in
    this visitor's data, or None."""
    for record in active_projects():
        if demo.START_PROJECT and record.get("name") == demo.START_PROJECT:
            return record["project_id"]
    return None


@router.get("/api/model")
def get_model() -> dict:
    # The setting, read from Model without the hall (workflow/docs/05-decisions.md #99).
    return {"provider": PROVIDER, "model": MODEL_IN_USE, "temperature": TEMPERATURE}
