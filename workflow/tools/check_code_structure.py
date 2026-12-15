"""
Check that source files follow global-standards/_CODE_STRUCTURE.md and
CONVENTIONS.md § Code checks: a first line saying what the file does, a
Contents block listing its sections and their declarations, and sections
in the code that match it.

Read-only: prints each problem and exits 1 if there is one. Run from the
project root (stdlib only, no .venv/ needed):
    python3 -m workflow.tools.check_code_structure
With --self-test, it checks itself on small samples instead.

Python is read with ast and tokenize, so text inside a string is never
taken for code. TypeScript is read line by line: a declaration is one
written at the start of a line. CSS has no declarations, so only its
sections are checked; a CSS file of only @import rules needs no block.
A section comment stands alone, with no rule line such as `# =====`
directly above or below it, and a Python module docstring's opening and
closing quotes each stand alone on their line: two rules of this
project's CONVENTIONS.md § Code checks rather than of _CODE_STRUCTURE.md.

The block's form, in each language's own comment (CSS: `/* Contents`,
then ` * ` lines, closed by ` */`):
    # Contents
    #
    # 1. Section name
    #    - declaration()
"""

# Contents
#
# 1. Settings
#    - PROJECT_ROOT
#    - CHECKED
#    - SKIPPED_PARTS
#    - Block
#
# 2. The Check
#    - RULE
#    - main()
#    - sources()
#    - check()
#    - read_block()
#    - compare()
#    - framed()
#
# 3. Python
#    - check_python()
#    - python_headings()
#    - python_declarations()
#
# 4. TypeScript
#    - TS_HEADING
#    - DECLARATION
#    - ARROW
#    - check_typescript()
#    - typescript_declarations()
#
# 5. CSS
#    - CSS_HEADING
#    - check_css()
#    - only_imports()
#
# 6. Self-Test
#    - GOOD_PYTHON
#    - GOOD_TYPESCRIPT
#    - GOOD_CSS
#    - SAMPLES
#    - self_test()

import ast
import io
import re
import sys
import tokenize
from dataclasses import dataclass, field
from pathlib import Path

# 1. Settings

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

# Checked recursively: (folder or file, from the project root; suffixes).
CHECKED = [
    ("app/center", {".py"}),
    ("app/desk", {".py"}),
    ("app/faculties", {".py"}),
    ("app/doors", {".py"}),
    ("app/screen", {".py"}),
    ("app/tools", {".py"}),
    ("app/server.py", {".py"}),
    ("app/screen/ui/src", {".ts"}),
    ("app/screen/ui/css", {".css"}),
    ("workflow/tools", {".py"}),
]

SKIPPED_PARTS = {"__pycache__", "node_modules", ".venv"}


@dataclass
class Block:
    """A Contents block as read: its sections in order, each with its
    listed names, and the lines in neither form."""

    sections: list[tuple[str, list[str]]] = field(default_factory=list)
    stray: list[str] = field(default_factory=list)


# 2. The Check

# A comment line of only one repeated `=`, `-` or `*`, in any of the three
# languages: `# =====`, `// -----`, `/* ***** */`.
RULE = re.compile(r"^(?:#|//|/\*) ?([=*-])\1{2,} ?(?:\*/)?$")


def main() -> int:
    if sys.argv[1:] == ["--self-test"]:
        return self_test()

    problems = [
        f"{path.relative_to(PROJECT_ROOT)}: {problem}"
        for path in sources()
        for problem in check(path.suffix, path.read_text(encoding="utf-8"))
    ]
    for problem in problems:
        print(problem)
    print(f"{len(problems)} problem(s)")
    return 1 if problems else 0


def sources() -> list[Path]:
    found = []
    for place, suffixes in CHECKED:
        root = PROJECT_ROOT / place
        paths = [root] if root.is_file() else sorted(root.rglob("*"))
        found += [
            path for path in paths if path.suffix in suffixes and not SKIPPED_PARTS & set(path.parts)
        ]
    return found


def check(suffix: str, text: str) -> list[str]:
    """What is wrong in one source; empty when nothing is. An empty file
    declares nothing and needs nothing."""
    if not text.strip():
        return []
    if suffix == ".py":
        return check_python(text)
    if suffix == ".css":
        return check_css(text)
    return check_typescript(text)


def read_block(lines: list[str], start: int, prefix: str) -> tuple[Block, int]:
    """The block after its `Contents` line at index start, running while
    lines start with the prefix's margin (`#`, `//`, ` *`), and the index
    of the first line after it."""
    margin = prefix.rstrip()
    heading = re.compile(rf"^{re.escape(prefix)}(\d+\. \S.*)$")
    name = re.compile(rf"^{re.escape(prefix)}   - ([\w$.]+(?:\(\))?)$")
    block = Block()
    end = start + 1
    while end < len(lines) and lines[end].startswith(margin):
        line = lines[end]
        if line.startswith(f"{margin}/"):
            break
        end += 1
        if line == margin:
            continue
        if match := heading.match(line):
            block.sections.append((match[1], []))
        elif (match := name.match(line)) and block.sections:
            block.sections[-1][1].append(match[1])
        else:
            block.stray.append(line)
    return block, end


def compare(
    block: Block,
    found: list[str],
    unsectioned: list[str],
    sectioned: list[list[str]] | None,
) -> list[str]:
    """Compares the block with the section headings found in the code and,
    unless sectioned is None (CSS), the names declared before the first
    section and in each one."""
    problems = [f"Contents line not in the block's form: {line!r}" for line in block.stray]
    headings = [heading for heading, _ in block.sections]
    numbers = [heading.split(".")[0] for heading in headings]
    if numbers != [str(n) for n in range(1, len(numbers) + 1)]:
        problems.append(f"Contents sections are not numbered 1 to {len(numbers)}")
    if headings != found:
        listed, there = ", ".join(headings), ", ".join(found)
        return [*problems, f"Contents lists [{listed}], the sections are [{there}]"]
    if sectioned is None:
        return problems

    problems += [f"{name} is in no section" for name in unsectioned]
    for (heading, names), declared in zip(block.sections, sectioned, strict=True):
        for name in declared:
            if name not in names:
                problems.append(f"{name} is not listed under {heading}")
        for name in names:
            # A method, such as Store.read(), is listed under its class.
            if name not in declared and name.split(".")[0] not in declared:
                problems.append(f"{name} is listed under {heading}, but is not there")
    return problems


def framed(lines: list[str], headings: list[tuple[int, str]]) -> list[str]:
    """Each section whose comment, at the given line index, has a rule
    line directly above or below it."""
    return [
        f"{heading} has a rule line beside its comment"
        for index, heading in headings
        if any(
            0 <= near < len(lines) and RULE.match(lines[near]) for near in (index - 1, index + 1)
        )
    ]


# 3. Python


def check_python(text: str) -> list[str]:
    try:
        tree = ast.parse(text)
    except SyntaxError as error:
        return [f"does not parse: {error}"]
    problems = []
    lines = text.split("\n")
    if ast.get_docstring(tree) is None or not text.startswith('"""'):
        problems.append("the first line is not a docstring saying what the file does")
    elif lines[0] != '"""' or lines[(tree.body[0].end_lineno or 1) - 1] != '"""':
        problems.append('the docstring\'s opening or closing """ is not alone on its line')

    declared = python_declarations(tree)
    if "# Contents" not in lines:
        return [*problems, "no Contents block"] if declared else problems
    block, end = read_block(lines, lines.index("# Contents"), "# ")

    # Line numbers from ast and tokenize are 1-based; end is an index.
    headings = [(row, heading) for row, heading in python_headings(text) if row > end]
    bounds = [row for row, _ in headings] + [len(lines) + 1]
    unsectioned = [name for row, name in declared if row < bounds[0]]
    sectioned = [
        [name for row, name in declared if low <= row < high]
        for low, high in zip(bounds, bounds[1:], strict=False)
    ]
    found = [heading for _, heading in headings]
    framing = framed(lines, [(row - 1, heading) for row, heading in headings])
    return problems + compare(block, found, unsectioned, sectioned) + framing


def python_headings(text: str) -> list[tuple[int, str]]:
    """Each `# N. Name` comment at the start of a line, with its line
    number; comment tokens only, never text in a string."""
    tokens = tokenize.generate_tokens(io.StringIO(text).readline)
    return [
        (token.start[0], match[1])
        for token in tokens
        if token.type == tokenize.COMMENT
        and token.start[1] == 0
        and (match := re.match(r"^# (\d+\. \S.*)$", token.string))
    ]


def python_declarations(tree: ast.Module) -> list[tuple[int, str]]:
    """The module's top-level names, as a block lists them, each with its
    first line (decorators included): functions with (), classes and
    assigned names bare. Dunder names, such as __all__, are left out."""
    names: list[tuple[int, str]] = []
    for node in tree.body:
        row = node.lineno
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef):
            row = min([row] + [d.lineno for d in node.decorator_list])
            suffix = "" if isinstance(node, ast.ClassDef) else "()"
            names.append((row, f"{node.name}{suffix}"))
        elif isinstance(node, ast.TypeAlias) and isinstance(node.name, ast.Name):
            names.append((row, node.name.id))
        elif isinstance(node, ast.Assign | ast.AnnAssign):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in targets:
                for leaf in ast.walk(target):
                    if isinstance(leaf, ast.Name):
                        names.append((row, leaf.id))
    seen: set[str] = set()
    unique = []
    for row, name in names:
        if name in seen or (name.startswith("__") and name.endswith("__")):
            continue
        seen.add(name)
        unique.append((row, name))
    return unique


# 4. TypeScript

TS_HEADING = re.compile(r"^// (\d+\. \S.*)$")

# A top-level declaration: written at the start of a line, optionally exported.
DECLARATION = re.compile(
    r"^(?:export\s+)?(?:default\s+)?(?:declare\s+)?(?:abstract\s+)?(?:async\s+)?"
    r"(function\s*\*?|class|interface|const\s+enum|enum|type|const|let|var)\s+([A-Za-z_$][\w$]*)"
)

# What follows a constant's name when it holds an arrow function, such as
# `= (x) =>`, `= async (` or `= <T>(`.
ARROW = re.compile(r"\s*(?::[^=]+)?=\s*(?:async\s*)?(?:<[^>]*>\s*)?(?:\(|[A-Za-z_$][\w$]*\s*=>)")


def check_typescript(text: str) -> list[str]:
    lines = text.split("\n")
    problems = []
    if not lines[0].startswith(("//", "/*")) or lines[0] == "// Contents":
        problems.append("the first line is not a comment saying what the file does")

    if "// Contents" not in lines:
        if typescript_declarations(lines):
            problems.append("no Contents block")
        return problems
    block, end = read_block(lines, lines.index("// Contents"), "// ")

    code = lines[end:]
    starts = [index for index, line in enumerate(code) if TS_HEADING.match(line)]
    found = [line[3:] for line in (code[index] for index in starts)]
    bounds = [*starts, len(code)]
    unsectioned = typescript_declarations(code[: bounds[0]])
    sectioned = [
        typescript_declarations(code[low:high]) for low, high in zip(bounds, bounds[1:], strict=False)
    ]
    framing = framed(code, list(zip(starts, found, strict=True)))
    return problems + compare(block, found, unsectioned, sectioned) + framing


def typescript_declarations(lines: list[str]) -> list[str]:
    """The top-level names in these lines, as a block lists them:
    functions, and constants holding arrow functions, with ()."""
    names: list[str] = []
    for line in lines:
        if match := DECLARATION.match(line):
            kind, name = match[1], match[2]
            is_function = kind.startswith("function") or (
                kind == "const" and ARROW.match(line, match.end())
            )
            entry = f"{name}()" if is_function else name
            if entry not in names:
                names.append(entry)
    return names


# 5. CSS

CSS_HEADING = re.compile(r"^/\* (\d+\. [^*]*\S) \*/$")


def check_css(text: str) -> list[str]:
    lines = text.split("\n")
    problems = []
    if not lines[0].startswith("/*") or lines[0] == "/* Contents":
        problems.append("the first line is not a comment saying what the file does")
    if "/* Contents" not in lines:
        if only_imports(text):
            return problems
        return [*problems, "no Contents block"]

    block, end = read_block(lines, lines.index("/* Contents"), " * ")
    headings = [
        (index, match[1])
        for index, line in enumerate(lines)
        if index >= end and (match := CSS_HEADING.match(line))
    ]
    found = [heading for _, heading in headings]
    return problems + compare(block, found, [], None) + framed(lines, headings)


def only_imports(text: str) -> bool:
    """True when the CSS, comments aside, is nothing but @import rules."""
    code = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    return all(line.startswith("@import") for line in code.split("\n") if line.strip())


# 6. Self-Test

GOOD_PYTHON = '''"""
A sample.
"""

# Contents
#
# 1. Values
#    - LIMIT
#    - TEXT
#    - Box
#
# 2. Showing
#    - show()

import sys


# 1. Values

LIMIT = 3
TEXT = """
# 9. Not a heading
fake = 1
"""


class Box:
    pass


# 2. Showing


def show() -> None:
    print(LIMIT, TEXT, file=sys.stdout)
'''

GOOD_TYPESCRIPT = """// A sample.

// Contents
//
// 1. Types
//    - Shape
//
// 2. Loading
//    - load()
//    - pick()

// 1. Types

export interface Shape {
  size: number;
}

// 2. Loading

export async function load(): Promise<Shape> {
  return { size: 1 };
}

export const pick = <T>(x: T): T => x;
"""

GOOD_CSS = """/* A sample. */

/* Contents
 *
 * 1. Layout
 * 2. Colour
 */

/* 1. Layout */

.a { display: flex; }

/* 2. Colour */

.a { color: red; }
"""

# (suffix, text, the problems check() should report)
SAMPLES: list[tuple[str, str, list[str]]] = [
    (".py", GOOD_PYTHON, []),
    (".ts", GOOD_TYPESCRIPT, []),
    (".css", GOOD_CSS, []),
    (
        ".py",
        GOOD_PYTHON.replace(
            "import sys\n\n\n# 1. Values\n", "import sys\n\n\n# =====\n# 1. Values\n# =====\n"
        ),
        ["1. Values has a rule line beside its comment"],
    ),
    (".py", GOOD_PYTHON.replace("LIMIT = 3\n", "LIMIT = 3\n# -----\n"), []),
    (".py", '"""\nOnly imports.\n"""\n\nimport sys\n', []),
    (".py", "", []),
    (".py", "import sys\n", ["the first line is not a docstring saying what the file does"]),
    (".py", '"""Doc."""\n', ['the docstring\'s opening or closing """ is not alone on its line']),
    (".py", '"""\nDoc."""\n', ['the docstring\'s opening or closing """ is not alone on its line']),
    (".py", '"""\nDoc.\n"""\n\n\ndef main():\n    pass\n', ["no Contents block"]),
    (".py", GOOD_PYTHON + "\n\ndef extra():\n    pass\n", ["extra() is not listed under 2. Showing"]),
    (
        ".py",
        GOOD_PYTHON.replace("class Box:\n    pass\n", ""),
        ["Box is listed under 1. Values, but is not there"],
    ),
    (
        ".py",
        GOOD_PYTHON.replace("\n# 2. Showing\n\n\ndef", "\n# 2. Shown\n\n\ndef"),
        ["Contents lists [1. Values, 2. Showing], the sections are [1. Values, 2. Shown]"],
    ),
    (
        ".py",
        GOOD_PYTHON.replace("#    - TEXT\n", "#    - TEXT, more\n"),
        [
            "Contents line not in the block's form: '#    - TEXT, more'",
            "TEXT is not listed under 1. Values",
        ],
    ),
    (
        ".ts",
        GOOD_TYPESCRIPT.replace("export const pick", "const late = 1;\nexport const pick"),
        ["late is not listed under 2. Loading"],
    ),
    (
        ".ts",
        GOOD_TYPESCRIPT.replace("// 1. Types\n\n", "const early = 1;\n\n// 1. Types\n\n"),
        ["early is in no section"],
    ),
    (
        ".ts",
        GOOD_TYPESCRIPT.replace("\n// 2. Loading\n\nexport", "\n// -----\n// 2. Loading\n\nexport"),
        ["2. Loading has a rule line beside its comment"],
    ),
    (
        ".ts",
        "export const x = 1;\n",
        ["the first line is not a comment saying what the file does", "no Contents block"],
    ),
    (
        ".css",
        GOOD_CSS.replace("/* 2. Colour */", "/* 2. Color */"),
        ["Contents lists [1. Layout, 2. Colour], the sections are [1. Layout, 2. Color]"],
    ),
    (".css", "/* A sample. */\n\n.a { color: red; }\n", ["no Contents block"]),
    (".css", '/* A sample. */\n\n/* Fonts. */\n@import url("a.css");\n', []),
]


def self_test() -> int:
    failed = 0
    for index, (suffix, text, expected) in enumerate(SAMPLES, 1):
        got = check(suffix, text)
        if got != expected:
            failed += 1
            print(f"sample {index}: expected {expected}, got {got}")
    print(f"{len(SAMPLES) - failed} of {len(SAMPLES)} sample(s) passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
