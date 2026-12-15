# Shared

What more than one area uses, and none owns.

## What belongs here

- The popover box, a small box next to what it is about: `placePopover.ts` places it, `openPopover.ts` opens it, `confirmPopover.ts` asks "are you sure?" with it.
- `editInPlace.ts`: a name edited in a text field in its own place (a node, the project's title).
- `errorLine.ts`: the "(error: …)" line under what failed.
- `dateText.ts`: how a date and a time of day are written ("28 Sep 2026", "20:27").
- `projectOrder.ts`: an account's projects in order, and a project's short id for the map.

What it needs: `ids.ts` and `dataShapes.ts`. What it gives: the above, to the areas.

## Rules

- It imports no area.
- A file comes here when a second area needs it, not before.

## In the principle's words

- **Word:** a six; no role word fits: it serves the hall
- **Relative to:** `app/screen/ui/`
- **Test:** the files it holds are made and checked without it (Six)
- **Held by:** `app/screen/ui/`
- **Holds:** its files, as threes; the popover box is one part in three files
