# Create

The left column, the sidebar: the active account's projects, and making and naming a project.

## What belongs here

- `accounts/`: the account switcher and the project list.
- `projectsForAccount.ts`: which projects belong to the active account, and which one to open.
- `createForm.ts`: making a project.
- `projectFromFolder.ts`: making a project from a folder on the server's machine.
- `renameProject.ts`: renaming a project from the map's title.

What it needs: `api/`, `user/`, `shared/` and `shell/`. What it gives: the sidebar, to `index.ts`.

## Rules

- It imports no other pane. `renameProject.ts` is installed by `canvas/mapPane.ts` (`workflow/TODO.md` 101).

## In the principle's words

- **Word:** a six
- **Relative to:** `panes/`
- **Test:** the files it holds are made and checked without it (Six)
- **Held by:** `panes/`
- **Holds:** its files as threes, and `accounts/` as a six
