# Accounts

The top of the sidebar and the projects under it (`workflow/docs/ui.md` § 1).

## What belongs here

- The account switcher: `brandButton.ts` (the button naming the active account) and `accountSwitcher.ts` (its menu of every live account, and Manage accounts).
- The project list: `panel.ts` (the sidebar's project area) and `projectList.ts` (the active account's projects, newest first).

What it needs: `user/activeAccount.ts`, `shared/` and `dataShapes.ts`. What it gives: the switcher and the list, to `index.ts`.

## Rules

- Making or changing an account is in Settings → Directory, not here.

## In the principle's words

- **Word:** a six
- **Relative to:** `panes/create/`
- **Test:** the files it holds are made and checked without it (Six)
- **Held by:** `panes/create/`
- **Holds:** two parts, the switcher and the list, each in two files
