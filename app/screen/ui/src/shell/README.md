# Shell

The frame around the workspace's three columns, not what is in them.

## What belongs here

- `columnWidths.ts`: the columns' widths and their resize handles.
- `chatColumn.ts`: the chat's column, which closes when dragged past its minimum.
- `pointerDrag.ts`: a drag on a handle, for the columns and the Current state panel.
- `chatCurtain.ts`: the chat lying over the map when the window is too narrow.
- `tip.ts`: the hover label for buttons that show only a symbol.
- `busyButton.ts`: a button marked busy while it waits.

What it needs: nothing outside itself. What it gives: the frame to `index.ts`, and the tip, the busy button and the pointer drag to every area.

## Rules

- It imports nothing outside itself.

## In the principle's words

- **Word:** a six; no role word fits: it serves the hall
- **Relative to:** `app/screen/ui/`
- **Test:** the files it holds are made and checked without it (Six)
- **Held by:** `app/screen/ui/`
- **Holds:** its files, as threes
