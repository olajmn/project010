"""
Tree as text — indented labels and paths. No model.

For the program and the LLM (what the chat sends the model), not a
human Print feature. Same shape text_to_tree.py parses so every
consumer looks at the same tree.
"""

# Contents
#
# 1. The tree as text
#    - tree_lines()
#    - find_path()
#    - find_node()
#    - path_label()
#    - id_at_path()
#    - path_lines()
#    - _collect()

# 1. The tree as text


def tree_lines(nodes: list) -> list[str]:
    """Indented labels from this forest, every node. A caller with a
    size limit cuts it and says so (chat/conversation.py)."""
    lines: list[str] = []
    _collect(nodes, 0, lines)
    return lines


def find_path(nodes: list, node_id: str) -> list[dict] | None:
    """Root-to-node list of node dicts, or None."""
    wanted = (node_id or "").strip()
    if not wanted:
        return None
    for node in nodes:
        if not isinstance(node, dict):
            continue
        if str(node.get("id") or "") == wanted:
            return [node]
        children = node.get("children")
        if isinstance(children, list):
            rest = find_path(children, wanted)
            if rest is not None:
                return [node, *rest]
    return None


def find_node(nodes: list, node_id: str) -> dict | None:
    """The node dict with this id, or None."""
    path = find_path(nodes, node_id)
    return path[-1] if path else None


def path_label(path: list[dict]) -> str:
    """A root-to-node path (find_path()) as its labels: "Rooms / Planning"."""
    return " / ".join((node.get("label") or "").strip() for node in path)


def id_at_path(nodes: list, labels: list[str]) -> str | None:
    """The id at a label path from the forest's top, first match at each
    level, or None."""
    level = nodes
    current_id: str | None = None
    for label in labels:
        wanted = label.strip()
        match = None
        for node in level:
            if not isinstance(node, dict):
                continue
            if (node.get("label") or "").strip() == wanted:
                match = node
                break
        if match is None:
            return None
        current_id = str(match.get("id") or "") or None
        if not current_id:
            return None
        children = match.get("children")
        level = children if isinstance(children, list) else []
    return current_id


def path_lines(nodes: list, node_id: str) -> list[str]:
    """Ancestors, this node, and its children — indented labels."""
    path = find_path(nodes, node_id)
    if path is None:
        return []
    lines: list[str] = []
    for depth, node in enumerate(path[:-1]):
        label = (node.get("label") or "").strip()
        if label:
            lines.append(f"{'  ' * depth}{label}")
    _collect(path[-1:], len(path) - 1, lines)
    return lines


def _collect(nodes: list, depth: int, lines: list[str]) -> None:
    for node in nodes:
        if not isinstance(node, dict):
            continue
        label = (node.get("label") or "").strip()
        if label:
            lines.append(f"{'  ' * depth}{label}")
        children = node.get("children")
        if isinstance(children, list):
            _collect(children, depth + 1, lines)
