"""
The routes for a project's tree: adding, importing, removing, moving and
renaming nodes, the outline preview, and a folder walked into nodes. No
model call in any of these.
"""

# Contents
#
# 1. Routes
#    - router
#    - post_add_node()
#    - post_import_outline()
#    - post_add_folder()
#    - post_remove_node()
#    - post_move_node()
#    - post_rename_node()
#    - post_outline_preview()

from typing import Annotated

from fastapi import APIRouter, Body

from backend.api.folder import folder_tree
from backend.api.request_bodies import (
    AddFolder,
    AddNode,
    ImportOutline,
    TextBody,
)
from backend.api.routes.common import clean, fail, load_project, map_change, text
from backend.project.tree.edit_map import (
    add_map_node,
    import_map_folder,
    import_map_outline,
    move_map_node,
    remove_map_node,
    rename_map_node,
)
from backend.project.tree.text_to_tree import parse_outline

# 1. Routes

router = APIRouter()


@router.post("/api/projects/{project_id}/map")
def post_add_node(
    project_id: str, body: Annotated[AddNode, Body(default_factory=AddNode)]
) -> dict:
    """One node the user named."""
    latest = load_project(project_id)
    return map_change(
        lambda: add_map_node(
            latest,
            body.label or "",
            parent_id=clean(body.parent_id),
        )
    )


@router.post("/api/projects/{project_id}/map/import")
def post_import_outline(
    project_id: str, body: Annotated[ImportOutline, Body(default_factory=ImportOutline)]
) -> dict:
    latest = load_project(project_id)
    return map_change(
        lambda: import_map_outline(
            latest,
            text=(body.text or "") if body.nodes is None else None,
            parent_id=clean(body.parent_id),
            unwrap=body.unwrap,
            forest=body.nodes,
        )
    )


@router.post("/api/projects/{project_id}/map/folder")
def post_add_folder(
    project_id: str, body: Annotated[AddFolder, Body(default_factory=AddFolder)]
) -> dict:
    """One folder on this computer becomes nodes. The walk is here, so the
    hall reads no disk (workflow/docs/05-decisions.md #102)."""
    latest = load_project(project_id)
    return map_change(
        lambda: import_map_folder(
            latest,
            folder_tree(body.path or ""),
            parent_id=clean(body.parent_id),
        )
    )


@router.post("/api/projects/{project_id}/map/{node_id}/remove")
def post_remove_node(project_id: str, node_id: str) -> dict:
    latest = load_project(project_id)
    return map_change(lambda: remove_map_node(latest, node_id))


@router.post("/api/projects/{project_id}/map/{node_id}/move-{direction}")
def post_move_node(project_id: str, node_id: str, direction: str) -> dict:
    """One place up or down among its siblings."""
    if direction not in ("up", "down"):
        raise fail(404, "Not Found")
    latest = load_project(project_id)
    return map_change(lambda: move_map_node(latest, node_id, direction))


@router.post("/api/projects/{project_id}/map/{node_id}/rename")
def post_rename_node(
    project_id: str,
    node_id: str,
    body: Annotated[TextBody, Body(default_factory=TextBody)],
) -> dict:
    """A new label for one node; its id stays."""
    label = text(body)
    latest = load_project(project_id)
    return map_change(lambda: rename_map_node(latest, node_id, label))


@router.post("/api/parse-outline-preview")
def post_outline_preview(
    body: Annotated[TextBody, Body(default_factory=TextBody)],
) -> dict:
    """The pasted text read as written, title line kept. Nothing is saved;
    no project needed."""
    return {"kept": parse_outline(body.text or "", unwrap=False)}
