# Review

How the latest changes are reviewed (`global-standards/AI_COLLABORATION_GUIDE.md` §10). Ask for it in plain words ("review today's changes") or with the shortcut `/review-step` (`.claude/commands/review-step.md`). The whole-project check is `/full-check` (`.claude/commands/full-check.md`).

Review the changes and report findings. Change nothing until asked.

## 1. Scope

The scope is what changed:

| Asked for | Changes reviewed |
|---|---|
| Nothing | The uncommitted changes (`git status --short`, `git diff HEAD`); if none, the last commit (`git show --stat HEAD`) |
| A number N | The last N commits (`git diff --stat HEAD~N`) |
| A time, such as "today" | The commits since then (`git log --since`), and the uncommitted changes |
| All | The whole project: follow `/full-check`, then § 3's whole-project look |

- Files git does not track, such as `glass-sketch.html`, are not reviewed.
- The Active item in `TODO.md`, or the newest Done line, says what the changes were meant to do. It does not decide which files are reviewed.
- Read each file in full where its first line, comments, Contents block or placement must be judged. Read unchanged files only to confirm a duplicate or a reference.
- Before § 3, read the guides for the kinds of file that changed: `global-standards/WRITING_STYLE_GUIDE.md` and `global-standards/_CONTENT_HIERARCHY.md` for Markdown, `global-standards/CODE_STYLE_GUIDE.md` and `global-standards/_CODE_STRUCTURE.md` for source code.

## 2. Checks

From the project root:

- `app/.venv/bin/python3 -m workflow.tools.project_check`
- From `app/`: `.venv/bin/python -m pytest -q`, when Python under `app/` changed
- From `app/screen/ui/`: `npx tsc --noEmit`, when TypeScript under `app/screen/ui/` changed

Report only the result, or the failure with its message. Retry a failing test once before reporting it.

## 3. Questions for each file

- The seven questions in `global-standards/AI_COLLABORATION_GUIDE.md` §10. The seventh is answered by `tools/check_code_structure.py`, which `project_check` runs.
- Does it follow `CONVENTIONS.md`?
- Does it add a second way of doing something that already has one? If so, is it named in `TODO.md` § Parallel paths?

Then: do `docs/04-current-state.md`, `docs/03-architecture.md`, `docs/ui.md`, `docs/chat.md` and `TODO.md` still match what changed? If something visible changed, the report names what to check in the running app.

**The whole project.** Asked for with "all", and taken by the last review of a Queue item (`COLLABORATION.md` § Before finishing). Besides `/full-check`, each file in the project is checked for having outgrown its first line, as `global-standards/AI_COLLABORATION_GUIDE.md` §10 says: its first line is compared with its Contents block, or with its top-level declarations where it has none, and the file is read in full only where a section or declaration is not covered by the first line.

## 4. Report

Short and plain, with little jargon.

- One line: what was reviewed (the commits, the time, or the files).
- One line per check: passed, or what failed.
- Findings, numbered, each with `file:line`, what is wrong, and the fix proposed. Keep "to fix" apart from "noticed, leave as it is", and say why for the second.
- If nothing is found, say so in one line.

End with "Shall I fix these?" Do not edit or fix before the answer.
