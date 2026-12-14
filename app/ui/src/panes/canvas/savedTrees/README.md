# Saved trees

The map's two ways to use an account's saved trees (`backend/project/saved_trees/`).

## What belongs here

- `saveTree.ts`: the ⋯ menu's Save as tree: a node's tree kept in the account's library.
- `insertTree.ts`: the picker that inserts a saved tree as new nodes, and deletes one from the library.

What it needs: `api/savedTrees.ts`, the node menu's context, and the popover box in `shared/`. What it gives: the two actions to the node menu and the bar under the map.

## Rules

- The two do not import each other.

## In the principle's words

- **Word:** a six
- **Relative to:** `panes/canvas/`
- **Test:** the files it holds are made and checked without it (Six)
- **Held by:** `panes/canvas/`
- **Holds:** its two files, as threes
