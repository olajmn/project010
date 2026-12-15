# Settings

The Settings pages (`screen/ui/settings/*.html`): accounts, projects and the app's setting, apart from the workspace.

## What belongs here

- One folder per tab, each with its own `page.ts` the page starts from: `general/` (theme, model), `directory/` (accounts and their projects), `archive/` (archived accounts and projects), and `details/` (one project's or account's log), reached from a row.
- `rows.ts`: the rows every page is built from.
- `formatting.ts`: how a date and a project's state are written in a row.
- `sendTo.ts`: Send…, which moves a project to another account, from a row in Directory or Archive.
- `busyAction.ts`: a row action's work, with its button busy, then the page repainted or the error shown.

What it needs: `api/`, `user/`, `shared/` and `shell/`. What it gives: the four pages.

## Rules

- Nothing outside this folder imports from it.

## In the principle's words

- **Word:** a six; no role word fits: it serves the hall, choosing which accounts and projects it shows
- **Relative to:** `app/screen/ui/`
- **Test:** the files it holds are made and checked without it (Six)
- **Held by:** `app/screen/ui/`
- **Holds:** a six per tab, and `rows.ts`, `formatting.ts`, `sendTo.ts` and `busyAction.ts` as threes directly
