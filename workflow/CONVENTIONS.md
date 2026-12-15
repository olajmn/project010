# Project Conventions

Technical standards for this codebase. Applies going forward.

## Contents

- Language
- Interface style
- Documentation neutrality
- New code placement
- Project structure
- Environment
- Code checks
- Security & privacy
- LLM backend

## Language

- English also applies to code, not just `docs/` (see `global-standards/WRITING_STYLE_GUIDE.md` §1): variable/function names, comments, docstrings, log/print strings, and prompts embedded in code must all be in English.
- Live conversation with the assistant while working on the project can still happen in Norwegian — this rule covers files that get committed, not the chat itself.

## Interface style

- No emojis anywhere in the UI (button labels, status text, headings) or in generated content. Plain text only.

## Documentation neutrality

- Code comments, docstrings, and `docs/` files state the reasoning or consequence itself, not the personal narrative of how/when/by whom it was noticed — "X breaks without Y", not the story of the screenshot that revealed it; "the goal was X", not X framed as something personally wanted. Dated entries where the date is the point (the "Date:" field in `docs/05-decisions.md`) keep their dates; only the voice around them stays neutral.
- "The user" as a term still refers to the *product's* end-user where that's the actual subject (e.g. "the data stays on the user's machine") — this rule is about not narrating this project's own build process as a personal story, not about avoiding the word.
- The exact, checkable patterns this rule means are defined once, in `tools/docs_lint.py` (`_CONFIRMED_PATTERNS`/`REVIEW_PATTERN`) — not restated here. Run it (`python3 workflow/tools/docs_lint.py`, from the project root — stdlib only, no `.venv/` needed) rather than checking by eye; update the patterns there, not this paragraph, when a new case turns up.

## New code placement

**Prefer** giving a **new capability** (feature, helper, pane behavior, policy with its own surface) its **own file** — or a small folder when several closely related files belong together — rather than appending the bulk of it into an existing “nearby” module. This is a default bias for reviewability, not a mandate to split every change.

- Existing files may gain a short import and a thin call site; they should not absorb a large new concern by default.
- Prefer a named home that matches the concern (`desk/saved_trees/`, `panes/canvas/savedTrees/`) when the boundary is real.
- Stay in the existing file when the change is clearly the same concern (bugfix, rename, small extension) or would only create a micro-file without a clear boundary.
- Goal: avoid +500-line dumps into a random open file; do not invent files for ceremony.

## Project structure

The root holds `workflow/` (the way of working: these files, `docs/`, `tools/`, `global-standards/`), the files Git and Claude Code read from the root (`README.md`, `CLAUDE.md`, `.claude/`, `.gitignore`), and each self-contained project as its own top-level folder (currently `app/` only — see the root `README.md`). Inside `workflow/`, a path to another workflow file is read from `workflow/`; a path to anything else from the root. A project's own runtime — `.venv/`, `requirements.txt`, `data/` — lives inside that project's own folder, never at the repository root; there is no root-level `.venv/` or `requirements.txt`. New source code belongs inside the relevant project's own subdirectory; source files must not be placed loose at the repository root.

See `docs/04-current-state.md` for which directories actually exist today and what's in each.

## Environment

- Each project here is self-contained: its own `.venv/`, its own `requirements.txt`, its own `data/` (see root `README.md`). For `app/`, that means `app/.venv/` and `app/requirements.txt` — there is no shared, repository-root virtual environment to activate instead.
- Each role folder in `app/` (`center/`, `desk/`, `faculties/`, `doors/`, `screen/`, `tools/`) is a Python package (`app/screen/ui/` is a separate TypeScript prototype, not part of them). Because their modules import from each other, project scripts must be run from `app/`'s own root using `-m` rather than as file paths — a plain file path will not work, since the imports rely on Python treating them as package members. `cd app/` first, then activate its environment once per terminal session (`source .venv/bin/activate`) to run things as plain `python -m ...` instead of `.venv/bin/python -m ...` each time. See `docs/04-current-state.md` for which modules actually exist and how to run them today.
- New dependencies: from within `app/`, install into its `.venv` (`.venv/bin/pip install <package>`), then add it to `requirements.txt` as `<package>==<version>`, sorted. The file lists only what the project uses directly; what those packages need themselves is installed with them.
- Every project's own `.venv/` is git-ignored — never commit it.

## Code checks

- Python under `app/` is formatted with `ruff format` and passes `ruff check` and `mypy`; their settings are in `app/pyproject.toml`. `tools/project_check.py` runs all three, so it reports a file that does not pass. Tests are not type-checked.
- Every source file follows `global-standards/_CODE_STRUCTURE.md`: each `.py` file in `app/`'s role folders (tests included), `app/server.py` and `workflow/tools/`, each `.ts` file in `app/screen/ui/src/`, and each `.css` file in `app/screen/ui/css/` (sections only). A Contents block lists one name per line (`#    - name()`), in the form `tools/check_code_structure.py`'s docstring shows; that script checks it, and `tools/project_check.py` runs it.
- A section comment stands alone: no rule lines (`# =====`, `// -----`) or other decoration directly above or below it. The rule is this project's, not `_CODE_STRUCTURE.md`'s; `tools/check_code_structure.py` checks it.
- A Python file's module docstring opens and closes with `"""` alone on its line, also when its text is one line. The rule is this project's, not `_CODE_STRUCTURE.md`'s, since it is Python's; `tools/check_code_structure.py` checks it too.

## Security & privacy

Security/privacy by design: every architecture, storage, or sync decision explicitly considers its privacy/security trade-off *before* being made, not patched on afterward. Every deferral is written down with why in `docs/05-decisions.md`, and revisited when the risk profile changes (e.g. going from single-user local to multi-user/cloud).

This does not mean gold-plating an MVP — effort should match actual current risk. It means the trade-off is always explicit, never silent.

The long-term principles this implies (local-first, end-to-end encryption for any synced data) are architecture, not a coding convention — see `docs/03-architecture.md` § 5. Current security status (what's encrypted today, what isn't yet): see `docs/04-current-state.md`.

## LLM backend

LLM provider configuration must remain replaceable; provider-specific implementation details (which provider, which model, the current call site) belong in `docs/04-current-state.md` and `docs/05-decisions.md`, not here — keeping this file accurate whenever the provider changes would otherwise mean editing a coding-standards document every time a current-state fact changes.
