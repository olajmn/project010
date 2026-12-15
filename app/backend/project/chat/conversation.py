"""
Puts together what the model is sent when you press Send, in order:

1. The system text: the fixed slots from chat_prompt.py, then the
   project background — its summary rows and every change
   (project/current_state/; the panel above the chat shows the summary and a
   per-day count instead), every name in its structure, and the part
   or the day of changes you have selected.
2. The earlier chat, as real back-and-forth messages.
3. Your new message.

No model call, nothing saved. The rules it keeps: workflow/docs/chat.md.
"""

# Contents
#
# 1. Settings
#    - MAX_TURNS
#    - STRUCTURE_TOKENS
#    - _REMOVED
#
# 2. The messages
#    - build_messages()
#    - past_turns()
#
# 3. The system text
#    - _system_text()
#    - _background()
#    - _within()
#
# 4. Naming parts and days
#    - _part_name()
#    - _day_tag()
#    - _with_focus()

from backend.model.budget import CHARS_PER_TOKEN
from backend.model.client import PROMPT_TOKENS
from backend.project.chat.chat_prompt import BEHAVIOR, EXAMPLES, LIMITS, ROLE, TASK
from backend.project.current_state.build_current_state import (
    changes_on_day_text,
    day_name,
)
from backend.project.node import (
    find_path,
    nodes_of,
    path_label,
    path_lines,
    tree_lines,
)

# 1. Settings

# Earlier turns kept per Send. Bounds prompt size on a local model;
# older turns stay saved and shown, just not re-sent.
MAX_TURNS = 20

# The structure's share of the prompt; past that, it is cut with a note.
STRUCTURE_TOKENS = PROMPT_TOKENS // 3

# How a part that is no longer in the tree is named to the model.
_REMOVED = " (since removed)"


# 2. The messages


def build_messages(
    latest: dict,
    note: str,
    history: list[dict],
    map_focus: str | None = None,
    focus_node_id: str | None = None,
    current_state: str | None = None,
    focus_day: str | None = None,
    about_removed: bool = False,
) -> list[dict]:
    """[{role, content}] for model.client.send_chat(). `current_state` is the
    project's current state as text (current_state/build_current_state.current_state_text()).
    `focus_day` (YYYY-MM-DD) is a selected day of changes; that day's
    changes are read from `history`.

    Only `focus_node_id` decides the selected part, and only when the
    part is in the tree now. `about_removed` is the one exception: the
    message was sent from a removed part's own conversation, so that
    part, named by `map_focus`, stays the subject, marked as removed."""
    nodes = nodes_of(latest)
    selected_day = changes_on_day_text(history, focus_day) if focus_day else None
    gone = (map_focus or "").strip() if about_removed else ""
    if gone and focus_node_id and find_path(nodes, focus_node_id) is not None:
        gone = ""  # it is in the tree after all
    system = _system_text(latest, focus_node_id, current_state, selected_day, gone)
    messages = [{"role": "system", "content": system}]
    messages.extend(past_turns(history, nodes))
    if gone:
        part: str | None = f"{gone}{_REMOVED}"
    else:
        # No saved label to fall back on: a selected part not in the tree is none.
        part = _part_name(None, focus_node_id, nodes)
    messages.append(
        {"role": "user", "content": _with_focus(note, part or _day_tag(focus_day))}
    )
    return messages


def past_turns(history: list[dict], nodes: list) -> list[dict]:
    """Saved chat turns as alternating user/assistant messages, oldest
    first. Map edits and the project's first record carry no chat turn
    and are skipped.

    A turn's part is named from `nodes` (the tree now): by its path, as
    it is called today, with its name then after a rename, or marked as
    removed."""
    turns: list[dict] = []
    for record in history:
        if record.get("event") != "chat":
            continue
        note = record.get("message") or ""
        reply = record.get("reply") or ""
        part = _part_name(record.get("map_focus"), record.get("focus_node_id"), nodes)
        focus = part or _day_tag(record.get("focus_day"))
        turns.append({"role": "user", "content": _with_focus(note, focus)})
        turns.append({"role": "assistant", "content": reply})
    return turns[-2 * MAX_TURNS :]


# 3. The system text


def _system_text(
    latest: dict,
    focus_node_id: str | None,
    current_state: str | None = None,
    selected_day: str | None = None,
    removed_part: str = "",
) -> str:
    slots = [
        ("ROLE", ROLE),
        ("TASK", TASK),
        ("BEHAVIOR", BEHAVIOR),
        ("LIMITS", LIMITS),
        ("EXAMPLES", EXAMPLES),
        (
            "PROJECT BACKGROUND",
            _background(
                latest, focus_node_id, current_state, selected_day, removed_part
            ),
        ),
    ]
    return "\n\n".join(f"{title}\n{text}" for title, text in slots if text)


def _background(
    latest: dict,
    focus_node_id: str | None,
    current_state: str | None,
    selected_day: str | None = None,
    removed_part: str = "",
) -> str:
    """The project as reference for this Send: name, current state, map, and
    the selected node, removed part, or day of changes."""
    name = (latest.get("name") or "").strip() or "untitled"
    parts = [
        "Reference for this conversation; look things up here when the "
        "question needs it.",
        f'Project: "{name}"',
    ]
    if current_state:
        # Computed from the project's saved changes, so it is fact; the
        # chat below is conversation.
        parts.append(
            "Current state (computed from the project's saved changes; treat "
            "it as fact):\n" + current_state
        )
    nodes = nodes_of(latest)
    structure = _within(tree_lines(nodes), STRUCTURE_TOKENS, "parts")
    parts.append(
        "Structure (names only, each indented under the part it belongs "
        "to):\n" + (structure or "The project has no parts yet.")
    )
    # Path from the top down to the selected part; nothing when the part
    # is not in the tree now.
    selected = (
        _within(path_lines(nodes, focus_node_id), STRUCTURE_TOKENS // 2, "lines")
        if focus_node_id
        else ""
    )
    if selected:
        parts.append(
            "The user has selected this part (shown with what it sits under "
            "and what it contains):\n" + selected
        )
    elif removed_part:
        parts.append(
            f'The user is asking about "{removed_part}", a part that was removed '
            "from the project. It is not in the structure above; earlier turns "
            'about it are tagged "(since removed)". Talk about it as removed.'
        )
    elif selected_day:
        parts.append(selected_day)
    else:
        parts.append(
            "Nothing is selected right now; talk about the project as a "
            "whole, not about a part from earlier in the conversation."
        )
    return "\n\n".join(parts)


def _within(lines: list[str], max_tokens: int, unit: str) -> str:
    """`lines` joined, or as many as fit `max_tokens` with a note that
    says how many of them are shown."""
    budget = max_tokens * CHARS_PER_TOKEN
    kept: list[str] = []
    used = 0
    for line in lines:
        used += len(line) + 1
        if used > budget:
            break
        kept.append(line)
    text = "\n".join(kept)
    if len(kept) < len(lines):
        text += (
            f"\n(Cut to fit: the first {len(kept)} of {len(lines)} {unit} are "
            "shown; the rest are left out.)"
        )
    return text


# 4. Naming parts and days


def _part_name(then: str | None, node_id: str | None, nodes: list) -> str | None:
    """A part as the model is told about it: its path from the top
    ("Rooms / Planning"), with "(then called <then>)" after a rename, or
    "<then> (since removed)" when it is no longer in the tree; none
    without an id."""
    then = (then or "").strip()
    wanted = (node_id or "").strip()
    if not wanted:
        return None
    path = find_path(nodes, wanted)
    if path is None:
        return f"{then}{_REMOVED}" if then else None
    name = path_label(path)
    if then and then != (path[-1].get("label") or "").strip():
        name += f" (then called {then})"
    return name


def _day_tag(focus_day: str | None) -> str | None:
    """A turn about one day of changes: "changes on 27 Sep"."""
    day = (focus_day or "").strip()
    return f"changes on {day_name(day)}" if day else None


def _with_focus(note: str, focus: str | None) -> str:
    """Tags a message with the node it was about, so turns about
    different nodes stay distinguishable in one conversation."""
    return f"[about: {focus}] {note}" if focus else note
