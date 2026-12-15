"""
Checks for build_current_state / current_state_text day-change pulse,
and for changes_text / changes_on_day_text - no files, no model.
"""

# Contents
#
# 1. Setup
#    - _local_day()
#    - NOW
#    - line()
#    - TAPE
#
# 2. Tests
#    - test_build_current_state()
#    - test_quiet_days_count_as_zero()
#    - test_old_timestamps_without_offset()
#    - test_created_only()
#    - test_empty_history()
#    - test_changes_text()
#    - test_changes_text_holds_the_whole_record()
#    - test_changes_on_selected_day()

from datetime import UTC, datetime

from center.current_state.build_current_state import (
    build_current_state,
    changes_on_day_text,
    changes_text,
    current_state_text,
    day_name,
)

# 1. Setup


def _local_day(at: str) -> str:
    return datetime.fromisoformat(at).astimezone().date().isoformat()


NOW = datetime(2026, 9, 25, 20, 0, tzinfo=UTC).astimezone()


def line(feedback, at, event=None, focus=None, nodes=None, name="House", **extra):
    record = {
        "project_id": 7,
        "name": name,
        "account_id": 3,
        "feedback": feedback,
        "created_at": at,
        "nodes": nodes or [],
    }
    if event:
        record["event"] = event
    if focus:
        record["map_focus"] = focus
    record.update(extra)
    return record


TAPE = [
    {"feedback": None, "event": "created", "created_at": "2026-09-20T10:00:00"},
    {
        "feedback": "Imported 1 node(s)",
        "event": "pasted",
        "created_at": "2026-09-20T10:05:00",
    },
    {
        "feedback": "Hello Note: hi",
        "event": "chat",
        "created_at": "2026-09-20T11:00:00",
    },
    {
        "feedback": "Renamed: A → B",
        "event": "renamed",
        "created_at": "2026-09-20T12:00:00",
    },
]


# 2. Tests


def test_build_current_state() -> None:
    tree = [{"label": "Rooms", "children": [{"label": "Kitchen"}, {"label": "Bath"}]}]
    history = [
        line(None, "2026-09-24T09:00:00.000+00:00", "created"),
        line("Added node: Rooms", "2026-09-24T09:01:00.000+00:00", "node_added"),
        line(
            "Added node under Rooms: Kitchen",
            "2026-09-25T10:00:00.000+00:00",
            "node_added",
        ),
        line(
            "Added node under Rooms: Bath",
            "2026-09-25T10:01:00.000+00:00",
            "node_added",
        ),
        line("Ok. Note: hi", "2026-09-25T11:00:00.000+00:00", "chat"),
        line(
            "Ok. Note: and this?",
            "2026-09-25T11:01:00.000+00:00",
            "chat",
            focus="Kitchen",
        ),
        line(
            "Renamed: House → Home",
            "2026-09-25T12:00:00.000+00:00",
            "renamed",
            nodes=tree,
            name="Home",
        ),
    ]
    state = build_current_state(history, now=NOW)

    # Chat and "created" excluded; Sep 24: node_added = 1; Sep 25: 2 adds + rename = 3.
    assert [(h["day"], h["changes"], h["text"]) for h in state["history"]] == [
        ("Today", 3, "3 changes"),
        ("Yesterday", 1, "1 change"),
    ], state["history"]
    assert state["earlier"] == 0

    summary = {row["label"]: row["text"] for row in state["summary"]}
    assert summary["Project"] == "Home", summary
    assert summary["Created"] == "24 Sep 2026", summary
    assert summary["Map"] == "3 nodes, 2 levels"
    assert "Top level" not in summary
    assert "Recent map work under" not in summary
    assert "Last talked about" not in summary
    assert "Last change" in summary
    assert list(summary) == ["Project", "Created", "Last change", "Map"], list(summary)

    text = current_state_text(state)
    assert text.startswith("Project: Home\nCreated: 24 Sep 2026")
    assert "Last change:" in text
    assert "changes" not in text  # the day pulse is for the panel only
    # Each pulse row carries a fixed date to select it by.
    assert all("date" in row for row in state["history"])


def test_quiet_days_count_as_zero() -> None:
    # Quiet days between first change and now are listed as 0.
    gap = build_current_state(
        [
            line(None, "2026-09-20T10:00:00.000+00:00", "created"),
            line("Added node: A", "2026-09-20T10:05:00.000+00:00", "node_added"),
        ],
        now=NOW,
    )
    days = [(h["day"], h["changes"]) for h in gap["history"]]
    assert days[0] == ("Today", 0), days
    assert days[-1] == ("20 Sep", 1), days
    assert sum(1 for _, n in days if n == 0) >= 1


def test_old_timestamps_without_offset() -> None:
    # Older timestamps (local time, no offset) still count; chat excluded.
    old = build_current_state(
        [
            {
                "project_id": 1,
                "name": "Old",
                "feedback": None,
                "event": "created",
                "created_at": "2026-09-20T10:00:00",
            },
            {
                "project_id": 1,
                "name": "Old",
                "feedback": "Imported 1 node(s)",
                "event": "pasted",
                "created_at": "2026-09-20T10:05:00",
                "nodes": [],
            },
            {
                "project_id": 1,
                "name": "Old",
                "feedback": "Hello Note: hi",
                "event": "chat",
                "created_at": "2026-09-20T11:00:00",
            },
        ],
        now=NOW,
    )
    assert old["history"][-1]["changes"] == 1, old["history"]


def test_created_only() -> None:
    # A project that was only created has had no changes yet, but its
    # first day still starts the pulse.
    fresh = build_current_state(
        [line(None, "2026-09-25T09:00:00.000+00:00", "created")], now=NOW
    )
    assert [(h["day"], h["changes"]) for h in fresh["history"]] == [("Today", 0)], (
        fresh["history"]
    )
    fresh_rows = [row["label"] for row in fresh["summary"]]
    assert "Created" in fresh_rows and "Last change" not in fresh_rows, fresh_rows


def test_empty_history() -> None:
    assert build_current_state([]) == {"summary": [], "history": [], "earlier": 0}


def test_changes_text() -> None:
    # What each change was, newest first, chat left out.
    lines = changes_text(TAPE, now=NOW).splitlines()
    assert lines[0] == "Every change saved in this project (newest first):"
    assert lines[1].endswith("— Renamed: A → B"), lines
    assert lines[2].endswith("— Imported 1 node(s)")
    assert lines[3].endswith("— Created")
    assert len(lines) == 4
    assert changes_text(TAPE[2:3], now=NOW) == ""


def test_changes_text_holds_the_whole_record() -> None:
    # Not only the latest ones: the history is part of the project.
    tape = [
        {
            "feedback": f"Added node: {n}",
            "event": "node_added",
            "created_at": "2026-09-20T10:00:00",
        }
        for n in range(40)
    ]
    lines = changes_text(tape, now=NOW).splitlines()
    assert len(lines) == 41
    assert lines[-1].endswith("— Added node: 0")


def test_changes_on_selected_day() -> None:
    # A selected day: every change that local day.
    day = _local_day("2026-09-20T12:00:00")
    picked = changes_on_day_text(TAPE, day, now=NOW).splitlines()
    assert picked[0] == (
        "The user has selected the changes on 20 Sep: 2 changes "
        "(1 imported, 1 renamed). Each one, newest first:"
    ), picked
    assert len(picked) == 4
    assert changes_on_day_text(TAPE, "2026-01-01", now=NOW).endswith(
        "none were saved that day."
    )
    assert day_name("2026-09-20", NOW) == "20 Sep"
