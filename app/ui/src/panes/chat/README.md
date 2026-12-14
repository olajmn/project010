# Chat

The right column: the chat about the open project, and its Current state panel above it.

## What belongs here

- `chatPane.ts`: fills the column for one project.
- The thread: `messageRow.ts`, `showOnlyThis.ts`, `focusPath.ts` (what the chat is about: a node, or a day of changes).
- The input: `sendMessage.ts`, `enterToSend.ts`, `growInput.ts`, and `commands/` (the slash commands).
- `chatToggle.ts`: the button that shows and hides the chat.
- `currentState/`: the Current state panel.

What it needs: `api/chat.ts`, `shell/`, the popover box, the error line and the date text in `shared/`, and `dataShapes.ts`. What it gives: the column, and its install functions, to `index.ts`.

## Rules

- It imports no other pane; `canvas/mapPane.ts` imports from it (`workflow/TODO.md` 101).

## In the principle's words

- **Word:** a six
- **Relative to:** `panes/`
- **Test:** the files it holds are made and checked without it (Six)
- **Held by:** `panes/`
- **Holds:** its files as threes, and `commands/` and `currentState/`, one part each, in several files
