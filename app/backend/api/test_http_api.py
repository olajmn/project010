"""The HTTP API as the browser uses it: real requests to a running server,
checked by status code and JSON. Storage points at a temporary folder;
the model is never called (slash commands, or a patched send_chat).

The server comes from conftest.py; the tests themselves only speak
HTTP, so they hold for any implementation of the same routes.
"""

# Contents
#
# 1. Setup
#    - ids()
#    - labels()
#    - account()
#    - project()
#
# 2. Reading
#    - test_empty_app()
#    - test_session_outside_demo()
#    - test_model_info()
#    - test_project_timeline()
#    - test_page_files()
#    - test_unknown_post_route()
#
# 3. Projects
#    - test_create_project()
#    - test_rename_project()
#    - test_bad_json_body()
#    - test_missing_body_counts_as_empty()
#    - test_archive_restore_delete_project()
#    - test_project_owner()
#
# 4. The map
#    - test_add_nodes()
#    - test_rename_move_remove_node()
#    - test_undo_and_redo()
#    - test_map_edit_errors()
#    - test_import_outline()
#    - test_parse_outline_preview()
#    - test_add_folder()
#
# 5. Saved trees
#    - test_saved_trees()
#
# 6. Chat
#    - test_chat_empty_text()
#    - test_chat_slash_command_needs_no_model()
#    - test_chat_reply()
#    - test_chat_model_failure_is_503()
#
# 7. Accounts
#    - test_accounts()
#    - test_an_archived_account_keeps_its_projects()
#    - test_an_account_holding_projects_cannot_be_deleted()
#    - test_an_account_log()
#    - test_chat_about_a_removed_part_is_saved_without_it()
#    - test_chat_about_a_removed_part_on_purpose()

import pytest

from backend.project.chat import reply as reply_module

# 1. Setup


def ids(node: dict) -> dict[str, str]:
    """label -> id for every node under the project root."""
    found = {}
    for child in node.get("children") or []:
        found[child["label"]] = child["id"]
        found.update(ids(child))
    return found


def labels(node: dict) -> list:
    return [(c["label"], labels(c)) for c in node.get("children") or []]


@pytest.fixture
def account(api) -> str:
    """The id of a live account, "Home"."""
    return api.post("/api/accounts", {"text": "Home"})[1]["id"]


@pytest.fixture
def project(api, account) -> dict:
    """Project 1, "House", with Rooms > Kitchen and Garden at the top."""
    _, view = api.post("/api/projects", {"text": "House", "account_id": account})
    pid = view["project_id"]
    api.post(f"/api/projects/{pid}/map", {"label": "Rooms"})
    _, view = api.post(f"/api/projects/{pid}/map", {"label": "Garden"})
    rooms = ids(view["node"])["Rooms"]
    _, view = api.post(
        f"/api/projects/{pid}/map", {"label": "Kitchen", "parent_id": rooms}
    )
    return view


# 2. Reading


def test_empty_app(api) -> None:
    assert api.get("/api/projects") == (200, [])
    assert api.get("/api/projects/archived") == (200, [])
    assert api.get("/api/accounts") == (200, [])


def test_session_outside_demo(api) -> None:
    assert api.get("/api/session") == (
        200,
        {"demo": False, "map_start_depth": None, "start_project_id": None},
    )


def test_model_info(api) -> None:
    status, info = api.get("/api/model")
    assert status == 200 and set(info) == {"provider", "model", "temperature"}


def test_project_timeline(api, project) -> None:
    pid = project["project_id"]
    status, timeline = api.get(f"/api/projects/{pid}/timeline")
    assert status == 200 and isinstance(timeline, list) and timeline
    assert api.get("/api/projects/99/timeline")[0] == 404


def test_page_files(api) -> None:
    assert api.get("/")[0] == 200
    assert api.get("/no-such-file.html")[0] == 404


def test_unknown_post_route(api) -> None:
    assert api.post("/api/nothing-here")[0] == 404


# 3. Projects


def test_create_project(api, account) -> None:
    status, view = api.post(
        "/api/projects", {"text": "  House  ", "account_id": account}
    )
    assert status == 200
    import uuid

    assert view["name"] == "House" and uuid.UUID(view["project_id"]).version == 4
    assert view["node"] is None  # an empty map has no tree yet
    assert {"thread", "current_state", "cancelled", "account_id"} <= set(view)
    # Empty text picks the next `New project N`.
    assert (
        api.post("/api/projects", {"text": "", "account_id": account})[1]["name"]
        == "New project 1"
    )
    assert [p["name"] for p in api.get("/api/projects")[1]] == [
        "New project 1",
        "House",
    ]
    # A project is always held.
    assert api.post("/api/projects", {"text": "X"}) == (404, "no such account")
    assert (
        api.post("/api/projects", {"text": "X", "account_id": "account_none"})[0] == 404
    )


def test_rename_project(api, project) -> None:
    pid = project["project_id"]
    status, view = api.post(f"/api/projects/{pid}/name", {"text": "Home"})
    assert status == 200 and view["name"] == "Home"
    assert api.post(f"/api/projects/{pid}/name", {"text": "  "})[0] == 400
    assert api.post("/api/projects/99/name", {"text": "X"}) == (404, "no such project")
    # Saving again moves created_at; started_at stays when it was made.
    assert view["started_at"] <= project["created_at"] <= view["created_at"]


def test_bad_json_body(api) -> None:
    assert api.post("/api/projects", raw=b"{not json") == (400, "invalid JSON")


def test_missing_body_counts_as_empty(api) -> None:
    assert api.post("/api/projects", raw=b"") == (404, "no such account")
    assert api.post("/api/accounts", raw=b"") == (400, "empty text")


def test_archive_restore_delete_project(api, project) -> None:
    pid = project["project_id"]
    status, view = api.post(f"/api/projects/{pid}/cancel")
    assert status == 200 and view["cancelled"] is True
    assert api.get("/api/projects")[1] == []
    assert [p["project_id"] for p in api.get("/api/projects/archived")[1]] == [pid]
    status, view = api.post(f"/api/projects/{pid}/restore")
    assert status == 200 and view["cancelled"] is False
    assert api.post(f"/api/projects/{pid}/delete") == (
        200,
        {"ok": True, "project_id": pid},
    )
    assert api.post(f"/api/projects/{pid}/delete")[0] == 404
    assert api.post("/api/projects/99/cancel")[0] == 404


def test_project_owner(api, project) -> None:
    pid = project["project_id"]
    _, account = api.post("/api/accounts", {"text": "Me"})
    status, view = api.post(f"/api/projects/{pid}/user", {"account_id": account["id"]})
    assert status == 200 and view["account_id"] == account["id"]
    # A project is always held: no way to take it without giving it.
    for body in ({"account_id": None}, {}, {"account_id": "account_none"}):
        assert api.post(f"/api/projects/{pid}/user", body)[0] == 404, body
    # Archived to archived: the holder changes, the archived state stays.
    api.post(f"/api/projects/{pid}/cancel")
    api.post(f"/api/accounts/{account['id']}/archive")
    _, other = api.post("/api/accounts", {"text": "Old"})
    api.post(f"/api/accounts/{other['id']}/archive")
    status, view = api.post(f"/api/projects/{pid}/user", {"account_id": other["id"]})
    assert status == 200 and view["account_id"] == other["id"] and view["cancelled"]


# 4. The map


def test_add_nodes(project) -> None:
    assert labels(project["node"]) == [("Rooms", [("Kitchen", [])]), ("Garden", [])]


def test_rename_move_remove_node(api, project) -> None:
    pid, node = project["project_id"], ids(project["node"])
    status, view = api.post(
        f"/api/projects/{pid}/map/{node['Kitchen']}/rename", {"text": "Bath"}
    )
    assert status == 200 and ids(view["node"])["Bath"] == node["Kitchen"]  # id stays
    _, view = api.post(f"/api/projects/{pid}/map/{node['Garden']}/move-up")
    assert [label for label, _ in labels(view["node"])] == ["Garden", "Rooms"]
    _, view = api.post(f"/api/projects/{pid}/map/{node['Rooms']}/remove")
    assert labels(view["node"]) == [("Garden", [])]


def test_undo_and_redo(api, project) -> None:
    pid, node = project["project_id"], ids(project["node"])
    # The page keeps where the log stood when it opened the project.
    since = {"since": project["undo"]["log_lines"]}
    api.post(f"/api/projects/{pid}/map/{node['Rooms']}/remove")
    api.post(f"/api/projects/{pid}/map/{node['Garden']}/rename", {"text": "Yard"})

    # Each undo goes one change further back; nodes return with their ids.
    _, view = api.post(f"/api/projects/{pid}/undo", since)
    assert labels(view["node"]) == [("Garden", [])]
    _, view = api.post(f"/api/projects/{pid}/undo", since)
    assert ids(view["node"]) == node
    assert labels(view["node"]) == [("Rooms", [("Kitchen", [])]), ("Garden", [])]
    # The project's own nodes were added before the page opened it.
    assert api.post(f"/api/projects/{pid}/undo", since) == (422, "nothing to undo")

    # Redo puts them back in order, then there is nothing left to redo.
    _, view = api.post(f"/api/projects/{pid}/redo", since)
    assert labels(view["node"]) == [("Garden", [])]
    _, view = api.post(f"/api/projects/{pid}/redo", since)
    assert labels(view["node"]) == [("Yard", [])]
    assert api.post(f"/api/projects/{pid}/redo", since) == (422, "nothing to redo")

    # A new edit after an undo ends what can be redone.
    api.post(f"/api/projects/{pid}/undo", since)
    _, view = api.post(f"/api/projects/{pid}/map", {"label": "Shed"})
    assert view["undo"]["redo_line"] is None
    assert api.post(f"/api/projects/{pid}/redo", since) == (422, "nothing to redo")

    # Every undo and redo is a new line in the log; nothing is erased.
    _, timeline = api.get(f"/api/projects/{pid}/timeline")
    texts = [entry["text"] for entry in timeline]
    assert "Undid: Removed node: Rooms (and 1 under it)" in texts
    assert "Redid: Renamed node: Garden → Yard" in texts


def test_map_edit_errors(api, project) -> None:
    pid, node = project["project_id"], ids(project["node"])
    # A refused edit is 422 with the reason as plain text.
    status, text = api.post(f"/api/projects/{pid}/map/p99/remove")
    assert status == 422 and isinstance(text, str) and text
    assert api.post(f"/api/projects/{pid}/map/{node['Rooms']}/move-up")[0] == 422
    assert (
        api.post(f"/api/projects/{pid}/map/{node['Kitchen']}/rename", {"text": " "})[0]
        == 400
    )
    assert api.post("/api/projects/99/map", {"label": "X"}) == (404, "no such project")


def test_import_outline(api, project) -> None:
    pid, node = project["project_id"], ids(project["node"])
    text = "Plan\n- Walls\n  - Paint\n- Floor\n"
    status, view = api.post(
        f"/api/projects/{pid}/map/import",
        {"text": text, "parent_id": node["Garden"]},
    )
    assert status == 200
    assert labels(view["node"])[1] == (
        "Garden",
        [("Walls", [("Paint", [])]), ("Floor", [])],
    )


def test_parse_outline_preview(api) -> None:
    status, preview = api.post(
        "/api/parse-outline-preview", {"text": "Plan\n- A\n- B\n"}
    )
    assert status == 200
    assert list(preview) == ["kept"]
    [plan] = preview["kept"]
    assert plan["label"] == "Plan"
    assert [n["label"] for n in plan["children"]] == ["A", "B"]


def test_add_folder(api, project, tmp_path) -> None:
    folder = tmp_path / "Docs"
    folder.mkdir()
    (folder / "notes.txt").write_text("hi", encoding="utf-8")
    pid = project["project_id"]
    status, view = api.post(f"/api/projects/{pid}/map/folder", {"path": str(folder)})
    assert status == 200 and labels(view["node"])[-1] == ("Docs", [("notes.txt", [])])
    assert (
        api.post(f"/api/projects/{pid}/map/folder", {"path": str(tmp_path / "no")})[0]
        == 422
    )


# 5. Saved trees


def test_saved_trees(api, project) -> None:
    pid, node = project["project_id"], ids(project["node"])
    status, saved = api.post(f"/api/projects/{pid}/map/{node['Rooms']}/save-tree")
    assert status == 200
    assert saved["name"] == "Rooms" and saved["node_count"] == 2 and saved["id"] == "t1"
    assert [t["id"] for t in api.get(f"/api/projects/{pid}/saved-trees")[1]] == ["t1"]

    status, view = api.post(
        f"/api/projects/{pid}/map/insert-tree",
        {"tree_id": "t1", "parent_id": node["Garden"]},
    )
    assert status == 200 and labels(view["node"])[1] == (
        "Garden",
        [("Rooms", [("Kitchen", [])])],
    )

    other = api.post("/api/accounts", {"text": "Work"})[1]["id"]
    _, other_view = api.post("/api/projects", {"text": "Office", "account_id": other})
    other_pid = other_view["project_id"]
    assert api.post(f"/api/projects/{other_pid}/saved-trees/t1/delete")[0] == 404

    assert api.post(f"/api/projects/{pid}/saved-trees/t1/delete")[0] == 200
    assert api.get(f"/api/projects/{pid}/saved-trees")[1] == []
    assert api.post(f"/api/projects/{pid}/saved-trees/t1/delete")[0] == 404
    assert api.post(f"/api/projects/{pid}/map/p99/save-tree")[0] == 422


# 6. Chat


def test_chat_empty_text(api, project) -> None:
    assert api.post(f"/api/projects/{project['project_id']}/chat", {"text": " "}) == (
        400,
        "empty text",
    )


def test_chat_slash_command_needs_no_model(api, project) -> None:
    status, view = api.post(
        f"/api/projects/{project['project_id']}/chat", {"text": "/id"}
    )
    assert status == 200 and view["toggle_map_ids"] is True


def test_chat_reply(api, project, monkeypatch) -> None:
    monkeypatch.setattr(reply_module, "send_chat", lambda messages: "Two rooms so far.")
    pid, node = project["project_id"], ids(project["node"])
    status, view = api.post(
        f"/api/projects/{pid}/chat",
        {
            "text": "what is here?",
            "focus_label": "Rooms",
            "focus_node_id": node["Rooms"],
        },
    )
    assert status == 200
    assert [m["text"] for m in view["thread"][-2:]] == [
        "what is here?",
        "Two rooms so far.",
    ]
    assert view["thread"][-2]["focus_node_id"] == node["Rooms"]


@pytest.mark.parametrize(
    "error, message",
    [
        (ConnectionError(), "the model is not running - start Ollama and try again"),
        (TimeoutError(), "that took longer than expected - try again in a moment"),
    ],
)
def test_chat_model_failure_is_503(api, project, monkeypatch, error, message) -> None:
    def fail(messages):
        raise error

    monkeypatch.setattr(reply_module, "send_chat", fail)
    assert api.post(f"/api/projects/{project['project_id']}/chat", {"text": "hi"}) == (
        503,
        message,
    )


# 7. Accounts


def test_accounts(api) -> None:
    status, account = api.post("/api/accounts", {"text": "Me"})
    assert status == 200 and account["text"] == "Me" and account["archived"] is False
    aid = account["id"]
    assert api.post("/api/accounts", {"text": ""})[0] == 400
    assert api.post(f"/api/accounts/{aid}/rename", {"text": "Us"})[1]["text"] == "Us"
    assert api.post(f"/api/accounts/{aid}/rename", {}) == (400, "missing text")
    assert api.post(f"/api/accounts/{aid}/archive")[1]["archived"] is True
    assert api.post(f"/api/accounts/{aid}/restore")[1]["archived"] is False
    assert api.post(f"/api/accounts/{aid}/delete")[0] == 200
    assert api.get("/api/accounts") == (200, [])
    for action in ("rename", "archive", "restore", "delete"):
        status, text = api.post(f"/api/accounts/{aid}/{action}", {"text": "X"})
        assert (status, text) == (404, "no such account"), action


def test_an_archived_account_keeps_its_projects(api, account, project) -> None:
    pid = project["project_id"]
    api.post(f"/api/accounts/{account}/archive")
    [view] = api.get("/api/projects")[1]
    assert view["project_id"] == pid and view["account_id"] == account
    assert view["cancelled"] is False
    api.post(f"/api/accounts/{account}/restore")
    assert api.get("/api/projects")[1][0]["account_id"] == account


def test_an_account_holding_projects_cannot_be_deleted(api, account, project) -> None:
    pid = project["project_id"]
    refused = (409, "the account still holds projects")
    api.post(f"/api/accounts/{account}/archive")
    assert api.post(f"/api/accounts/{account}/delete") == refused
    api.post(f"/api/projects/{pid}/cancel")  # archived projects count too
    assert api.post(f"/api/accounts/{account}/delete") == refused
    api.post(f"/api/projects/{pid}/delete")
    assert api.post(f"/api/accounts/{account}/delete")[0] == 200


def test_an_account_log(api, account, project, data_dir) -> None:
    pid = project["project_id"]
    _, other = api.post("/api/accounts", {"text": "Other"})
    api.post(f"/api/projects/{pid}/user", {"account_id": other["id"]})
    status, log = api.get(f"/api/accounts/{account}/log")
    assert status == 200
    assert [(e["kind"], e["project"]) for e in log] == [
        ("Created", "House"),
        ("Sent", "House"),
    ]
    assert log[-1]["account"] == other["id"]
    assert api.get("/api/accounts/account_none/log") == (404, "no such account")
    # Deleting the account for good erases its log with it.
    assert api.post(f"/api/accounts/{account}/delete")[0] == 200
    assert not (data_dir / "accounts" / account).exists()


def test_chat_about_a_removed_part_is_saved_without_it(
    api, project, monkeypatch
) -> None:
    # The screen may still hold a part that was removed (workflow/docs/05-decisions.md #76).
    monkeypatch.setattr(reply_module, "send_chat", lambda messages: "Fine.")
    pid = project["project_id"]
    status, view = api.post(
        f"/api/projects/{pid}/chat",
        {"text": "and this?", "focus_label": "Ghost", "focus_node_id": "p99"},
    )
    assert status == 200
    asked = view["thread"][-2]
    assert asked["text"] == "and this?"
    assert "focus" not in asked and "focus_node_id" not in asked


def test_chat_about_a_removed_part_on_purpose(api, project, monkeypatch) -> None:
    # Sent from the removed part's own conversation, it stays in that frame.
    monkeypatch.setattr(reply_module, "send_chat", lambda messages: "Fine.")
    pid = project["project_id"]
    status, view = api.post(
        f"/api/projects/{pid}/chat",
        {
            "text": "can we still talk about this?",
            "focus_label": "Ghost",
            "focus_node_id": "p99",
            "about_removed": True,
        },
    )
    assert status == 200
    asked = view["thread"][-2]
    assert (asked["focus"], asked["focus_node_id"], asked["removed"]) == (
        "Ghost",
        "p99",
        True,
    )
