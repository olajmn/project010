"""
Reading a label path from a slash-command's text (/add, /select, …).
The id at a path is faculties/tree_text/tree_as_text.id_at_path().
"""

# Contents
#
# 1. Label paths
#    - args_after_command()
#    - path_segments()
#    - _SLASH_HINT
#    - slash_path_error()

# 1. Label paths


def args_after_command(note: str) -> str:
    """Text after the `/command` token, or empty."""
    text = (note or "").strip()
    if not text:
        return ""
    parts = text.split(None, 1)
    if len(parts) < 2:
        return ""
    return parts[1].strip()


def path_segments(args: str) -> list[str]:
    """Split `A / B / C` into labels (spaces around `/` required)."""
    return [p.strip() for p in (args or "").split(" / ") if p.strip()]


_SLASH_HINT = (
    "Put spaces around every / like: Parent / Child "
    "(not Parent /Child or Parent/Child)."
)


def slash_path_error(args: str) -> str | None:
    """If `args` uses `/` incorrectly, return an error; else None.

    Path syntax is only `Label / Label / …`. A lone `/` glued to a
    word (e.g. `CLIENT /hey`) must not become a node label.
    """
    text = (args or "").strip()
    if "/" not in text:
        return None
    if " / " not in text:
        return _SLASH_HINT
    for seg in path_segments(text):
        if "/" in seg:
            return _SLASH_HINT
    return None
