# Collaboration

How an AI coding session should work with this project — not what the project is (see `docs/00-brief.md`) or how code should look (see `CONVENTIONS.md`).

This is the project-specific instance of `global-standards/AI_COLLABORATION_GUIDE.md`'s general model.

## Contents

- Docs
- Tools
- Working style
- Before finishing
- Documentation tooling
- Meta-coherence

## Docs

Different questions about this project are answered by different documents, with different reliability — the same source-role model as `global-standards/AI_COLLABORATION_GUIDE.md` §2, mapped onto this project's actual `docs/` vault:

| Question | Start with | Role |
|---|---|---|
| What is the project trying to be? | `docs/00-brief.md` | Identity/vision — stable, rarely revisited |
| What's known from outside the project? | `docs/01-research.md` | External evidence — informs product/architecture, not settled itself |
| What is the product, concretely? | `docs/02-product.md` | Scope/intent — what's being built, not how |
| How is it built? | `docs/03-architecture.md` | Layers and boundary rules — verify against the code when it matters |
| How does the screen look, and where is UI code? | `docs/ui.md` | Layout, look, and the `src/` ↔ `css/` mirror — verify against the UI |
| How does the chat build what the model is sent? | `docs/chat.md` | The path of one message and the rules its tests check — verify against the code |
| What is true now? | `docs/04-current-state.md` | Orientation only — verify against relevant code, structure, or runtime behavior when it matters |
| Why was it done this way? | `docs/05-decisions.md` | Settled, unless explicitly flagged |
| What happened, and when? | `docs/05-decisions.md` and git history | Accurate for its date — not for today |
| What might happen? | `TODO.md` § Ideas | Not decided, not built |
| Where does each part belong? | `global-standards/STELLATA.md`, `global-standards/STELLATA_DEFINITIONS.md` | The principle and the meaning of its words, with their tests and the method; the same for every project |
| How is the principle answered here? | `docs/03-architecture.md` § 1 | The project's words translated to the principle's. Its form is in `global-standards/FORM.md`: also a readme in each folder that holds more than one part |

Keep fact, hypothesis, decision, and open question separate (`global-standards/AI_COLLABORATION_GUIDE.md` §5). Only `docs/05-decisions.md` holds settled decisions. If one seems wrong, say why and flag it explicitly, rather than quietly working around it.

## Tools

Four scripts keep the mapping above honest — against itself and against the actual repository. Each owns a different concern; see each script's own docstring for exactly what it checks.

- **`tools/docs_check.py`** — structural integrity of `docs/`: expected files present, `[[wikilinks]]` and `docs/<name>.md` references resolve, each doc's own heading number matches its filename.
- **`tools/docs_lint.py`** — this project's documentation-neutrality style rule (`CONVENTIONS.md`), on `docs/` and code comments/docstrings.
- **`tools/check_code_structure.py`** — every source file against `global-standards/_CODE_STRUCTURE.md` (`CONVENTIONS.md` § Code checks): its first line, its Contents block, and sections that match it. `--self-test` checks the checker.
- **`tools/project_check.py`** — broader repository orientation: wraps the three above as sub-checks, plus git status, whether `docs/04-current-state.md` is older than the areas it describes, `app/`'s actual `backend/` tree, an import smoke test, Ruff (lint and format) and mypy, whether each project's log replays to its tree, and a few repo-hygiene checks nothing else covers.

At the start of a session, run (from the project root, against `app/`'s own venv - the only project this script's code checks target):

    app/.venv/bin/python3 -m workflow.tools.project_check

then read `docs/04-current-state.md`. The output is what's mechanically observable right now, not proof the project is verified — each script only reports what it actually checks (see `global-standards/AI_COLLABORATION_GUIDE.md` §1).

`/full-check` (`.claude/commands/full-check.md`) runs `project_check.py`, the tests (pytest), and the UI type check, then a read-only review for dead code, duplicates, and stale text, and reports a compact summary rather than raw output — the version of the above actually meant to be typed day to day.

Before renaming, moving, or deleting anything another file might reference, grep the vault and the code for the old name first; run `tools/project_check.py` afterward as the mechanical backstop, not a substitute for the grep.

Re-run `tools/project_check.py` before a consequential change, or once meaningful time or changes have passed since it last ran — it's cheap enough that this is rarely the wrong call.

`tools/before_writing.py`, run by a hook in `.claude/settings.json` before each Write and Edit, gives the session the folder readme and the writing or code guide a file needs before its first write of that kind. It is a help, not what the rules stand on.

`/review-step` (`.claude/commands/review-step.md`) reviews the latest changes as `REVIEW.md` says: findings only, no fixes until asked.

## Working style

- A small fix, in one existing file, with no new behaviour and no new file, is shown in the conversation and made without an Active item. Everything else follows the steps below.
- A step starts as the Active item in `TODO.md` before the work starts: what changes, which files and folders, and which existing code it reuses. The plan is shown in the conversation and agreed first.
- Steps are planned one at a time. Before a step's work starts, it is split into small steps, in order, each naming the files it creates or changes.
- When a step's work is done, it is checked against the plan; a difference is either fixed or written into the plan with its reason.
- New decisions and conventions are shown in the conversation before they are written to a file.

## Before finishing

A step's last small step, after its checks, is the review in `global-standards/AI_COLLABORATION_GUIDE.md` §10, over every file the step created or changed; `REVIEW.md` says how. When a Queue item is done, its last review also takes the whole-project look (`REVIEW.md` § 3).

If your changes alter what's true about the project, update
`docs/04-current-state.md` before ending the session (see
`global-standards/AI_COLLABORATION_GUIDE.md` §8 for why a stale one is
worse than none).

If the session added or leaned on a **second path** beside an old one
(two ways of doing the same thing), also update `TODO.md`
§ Parallel paths — dual code is fine; unnamed dual code is how the base
turns into a mess.

## Documentation tooling

Several tools, different roles:

- **Paper** — thinking: brainstorming, sketches, questions, random ideas.
- **Obsidian** (`docs/`) — understanding and documenting. The project's permanent knowledge base.
- **Excel** — structuring and comparing (competitors, features, research, assessments, experiments); see `docs/01-research.md`'s comparison table for the in-vault version of the same thing.
- **GitHub** — building and documenting the software itself.

## Meta-coherence

A loose guideline, not a rule: documentation counts as real project information, not scratch, even though it isn't code — the reasoning behind a decision, or the shape of an idea before it's built, is still part of what the project actually is. The vault as a whole should read as one coherent, connected thing, not disconnected fragments.

Just naming how this vault already works:

- Cross-linked via `[[references]]` rather than left as isolated files
- Historical, dated entries preserved as accurate records of what was true when written, rather than rewritten once something changes (see `docs/05-decisions.md`)
- Code and docs reference each other in both directions — a docstring points to the doc that explains why, a doc points to the file that implements it
