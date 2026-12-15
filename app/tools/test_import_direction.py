"""
Checks that the role folders import each other only in one direction:
the doors, the desk and the screen use the center, the center uses only
the faculties, and nothing uses the tools.
"""

# Contents
#
# 1. The Rule
#    - APP
#    - MAY_USE
#    - KNOWN_EXCEPTIONS
#
# 2. Tests
#    - test_every_import_follows_the_direction()
#    - test_every_known_exception_still_exists()
#
# 3. Reading the Imports
#    - _imports_between_roles()

import ast
from pathlib import Path

# 1. The Rule

APP = Path(__file__).resolve().parents[1]

# For each role folder, the other role folders its files may import.
MAY_USE = {
    "faculties": set(),
    "center": {"faculties"},
    "doors": {"center", "faculties", "desk"},
    "desk": {"center", "faculties", "doors", "screen"},
    "screen": {"center", "faculties", "doors", "desk"},
    "tools": {"center", "faculties", "doors", "desk", "screen"},
}

# Imports against the direction, kept until a later step removes them:
# each is a file, from APP, and the role folder it imports.
KNOWN_EXCEPTIONS = {
    ("center/changes/undo.py", "doors"),
    ("center/chat/conversation.py", "doors"),
    ("center/chat/reply.py", "doors"),
    ("center/record/lifecycle.py", "desk"),
    ("center/record/lifecycle.py", "doors"),
    ("center/record/rename.py", "doors"),
    ("center/record/resolver.py", "doors"),
    ("center/timeline.py", "doors"),
    ("center/tree/edit_map.py", "doors"),
    ("doors/browser/app.py", "screen"),
    ("doors/browser/routes/setting.py", "screen"),
}


# 2. Tests


def test_every_import_follows_the_direction() -> None:
    against = {
        (file, target)
        for file, target in _imports_between_roles()
        if target not in MAY_USE[file.split("/")[0]]
    }
    assert sorted(against - KNOWN_EXCEPTIONS) == []


def test_every_known_exception_still_exists() -> None:
    # An import removed from the code is taken out of KNOWN_EXCEPTIONS.
    assert sorted(KNOWN_EXCEPTIONS - _imports_between_roles()) == []


# 3. Reading the Imports


def _imports_between_roles() -> set[tuple[str, str]]:
    """Each file in a role folder and each other role folder it imports,
    counting imports inside functions too."""
    found = set()
    for role in MAY_USE:
        for path in (APP / role).rglob("*.py"):
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                if isinstance(node, ast.Import):
                    modules = [alias.name for alias in node.names]
                elif isinstance(node, ast.ImportFrom) and node.level == 0:
                    modules = [node.module or ""]
                else:
                    continue
                for module in modules:
                    target = module.split(".")[0]
                    if target in MAY_USE and target != role:
                        found.add((path.relative_to(APP).as_posix(), target))
    return found
