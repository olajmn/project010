"""
The route for the chat: one message in, the project with the reply out.
"""

# Contents
#
# 1. Routes
#    - router
#    - _MODEL_FAILED
#    - _MODEL_UNREACHABLE
#    - post_chat()
#    - _day()

from datetime import date
from typing import Annotated

from fastapi import APIRouter, Body

from backend.api.answers_to_browser import project_view
from backend.api.request_bodies import ChatMessage
from backend.api.routes.common import clean, fail, load_project
from backend.project.chat.reply import reply

# 1. Routes

router = APIRouter()

_MODEL_FAILED = "that took longer than expected - try again in a moment"
_MODEL_UNREACHABLE = "the model is not running - start Ollama and try again"


@router.post("/api/projects/{project_id}/chat")
def post_chat(
    project_id: str, body: Annotated[ChatMessage, Body(default_factory=ChatMessage)]
) -> dict:
    note = (body.text or "").strip()
    if not note:
        raise fail(400, "empty text")
    latest = load_project(project_id)
    try:
        result = reply(
            latest,
            note,
            map_focus=clean(body.focus_label),
            focus_node_id=clean(body.focus_node_id),
            focus_day=_day(body.focus_day),
            about_removed=body.about_removed,
        )
    except Exception as e:
        # One failed model call must not crash the server; the user gets
        # a fixed message, the terminal gets the real error.
        print(f"(debug: {e})")
        # ollama raises the builtin ConnectionError when nothing listens.
        raise fail(
            503, _MODEL_UNREACHABLE if isinstance(e, ConnectionError) else _MODEL_FAILED
        ) from e
    return project_view(
        result["record"],
        select=result.get("select"),
        toggle_map_ids=bool(result.get("toggle_map_ids")),
    )


def _day(raw) -> str | None:
    """A YYYY-MM-DD day, or None when missing or not a date."""
    value = clean(raw)
    if value is None:
        return None
    try:
        return date.fromisoformat(value).isoformat()
    except ValueError:
        return None
