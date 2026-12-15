Run the full project verification routine, in order. Steps 1–4 are
mechanical; step 5 is a read-only review. Change nothing unless asked —
report, then offer fixes.

1. **Orient.** Read `workflow/docs/04-current-state.md` and `workflow/TODO.md` (Active,
   § Parallel paths). They say what is supposed to be true and what is
   already known, so known items are not reported as new.
2. **`project_check`**: `app/.venv/bin/python3 -m workflow.tools.project_check`
   from the project root — git status, whether `workflow/docs/04-current-state.md`
   is stale, `app/`'s role folders, an import smoke test, Ruff, mypy,
   stale code-path mentions, modules with no inbound import, and
   `docs_check.py` / `docs_lint.py`.
3. **Tests**: `.venv/bin/python -m pytest -q` from `app/` — runs every
   `test_*` function under `app/`'s role folders (`app/pyproject.toml`).
4. **UI type check**: `npx tsc --noEmit` from `app/screen/ui/` (no output means
   no type errors; nothing is written to `screen/ui/dist/`).
5. **Review** — look for what the scripts cannot see. Spot-check with
   grep and targeted reads; this is a sweep, not a full audit:
   - **Dead code:** the no-inbound-import modules from step 2; functions,
     exports, CSS classes, or API routes nothing calls or uses.
   - **Duplicates / parallel paths:** the same job done in two places
     (two helpers, two UI paths, two ways to save the same thing). One
     not listed in `workflow/TODO.md` § Parallel paths is a finding.
   - **Stale text:** comments, docstrings, or docs naming files,
     functions, sections, or behavior that no longer exist; tables in
     `workflow/docs/03-architecture.md`, `workflow/docs/04-current-state.md`, and
     `workflow/docs/ui.md` that no longer match the code.
   - **Leftovers:** planner-era names or fields in live code paths
     beyond those already listed in `workflow/docs/04-current-state.md` § 5 and
     `workflow/TODO.md`.

**Report** compactly:
- What is clean (one line per step).
- Findings, each with `file:line`, what it is, and a suggestion: fix now,
  add to `workflow/TODO.md`, or already known (say where). A docs_lint REVIEW
  hit that is fine gets reworded so it no longer matches.
- Don't dump raw output unless something is actually wrong; retry a
  failing test once before reporting it.

If `workflow/docs/04-current-state.md` is flagged stale and real code or
architecture changed since it was last touched (not just doc-only
edits), offer to bring it back in sync — don't silently skip it, but
don't rewrite it if nothing substantive changed.
