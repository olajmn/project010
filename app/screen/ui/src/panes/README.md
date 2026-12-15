# Panes

The workspace's three columns: one project shown as its map and its chat, and the projects to choose from.

## What belongs here

- `create/`: the sidebar: the active account and its projects, and making a project.
- `canvas/`: the map of the open project.
- `chat/`: the chat about it, and its Current state.

What it needs: `api/`, `user/`, `shared/` and `shell/`. What it gives: the three columns, wired by `index.ts`.

## Rules

- A pane does not import another pane; `index.ts` wires them. `canvas/mapPane.ts` still fills the chat and installs the title rename from `create/` (`workflow/TODO.md` 101).

## In the principle's words

- **Word:** the hall
- **Relative to:** `app/screen/ui/`, where it is a six
- **Test:** it is said in one sentence, the first line above (The hall)
- **Held by:** `app/screen/ui/`
- **Holds:** the three columns, as sixes
