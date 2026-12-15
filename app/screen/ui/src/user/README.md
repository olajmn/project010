# User

What the browser remembers for the user, kept in its storage between visits.

## What belongs here

- `activeAccount.ts`: the active account, and the last project opened under each.
- `theme.ts`: the Light or Dark theme.

What it needs: the browser's storage. What it gives: the active account to the sidebar and Settings, and the theme to every page.

## Rules

- It imports nothing outside itself but `ids.ts`.
- What the screen remembers for itself (column widths, open panels, the map's view) is still kept by the files that use it (`app/screen/ui/README.md`, `workflow/TODO.md` 105).

## In the principle's words

- **Word:** a portico
- **Relative to:** `app/screen/ui/`, where it is a six
- **Test:** the browser's storage reaches the hall only through it (A portico); not yet met, see the rule above
- **Held by:** `app/screen/ui/`
- **Holds:** its files, as threes
