# Canvas

The middle column: the open project's map, its top bar and the bar under it (`workflow/docs/ui.md` § 2).

## What belongs here

- `mapPane.ts`: draws the column for one project and wires the rest.
- Drawing the map: `drawNodes.ts`, `nodeFamily.ts` (who is under whom), `spacing.ts`, `hiddenSelection.ts`, `idView.ts`, and the folders `lines/` (the lines between nodes), `lineView/` (text or lines, by zoom) and `zoomAndPan/`.
- What a node does: `nodeMenu.ts` (the ⋯ menu), `renameNode.ts`.
- The bar under the map: `bottomBar.ts`, `addMenu.ts`, `pasteForm.ts`, `folderForm.ts`, `copyAsText.ts`.
- `undo.ts`: undo and redo.
- `savedTrees/`: saving a node's tree, and inserting a saved one.

What it needs: `api/`, `user/`, `shared/`, `shell/` and `dataShapes.ts`, and `demo/mapStartDepth.ts` (`workflow/TODO.md` 106). What it gives: `installMapPane()` to `index.ts`.

## Rules

- Who is under whom is worked out once, in `nodeFamily.ts`; drawing and copying read it.
- `mapPane.ts` still imports from `chat/` and `create/` (`workflow/TODO.md` 101).

## In the principle's words

- **Word:** a six
- **Relative to:** `panes/`
- **Test:** the files it holds are made and checked without it (Six)
- **Held by:** `panes/`
- **Holds:** its files as threes, and `lines/`, `lineView/`, `zoomAndPan/` and `savedTrees/`; the first three are one part each, in several files
