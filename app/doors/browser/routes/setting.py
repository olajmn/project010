"""
The routes for the setting the hall runs in: whether it runs as the public
demo, which model answers, and the folder dialog on the server's machine.
Not the hall's; read from screen/demo/, doors/model/client.py and doors/folders/
(workflow/docs/03-architecture.md § 1).
"""

# Contents
#
# 1. Routes
#    - router
#    - get_session()
#    - _start_project_id()
#    - get_model()
#    - post_choose_folder()

from fastapi import APIRouter

from doors.browser.answers_to_browser import active_projects
from doors.browser.routes.common import fail
from doors.folders import choose_folder
from doors.model.client import MODEL_IN_USE, PROVIDER, TEMPERATURE
from screen import demo

# 1. Routes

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


@router.post("/api/choose-folder")
def post_choose_folder() -> dict:
    """Opens the macOS folder dialog. Cancel returns an empty path."""
    try:
        return {"path": choose_folder()}
    except ValueError as e:
        raise fail(422, str(e)) from e
