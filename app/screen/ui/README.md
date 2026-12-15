# UI

The app's pages in the browser: the workspace (`index.html`), Settings (`settings/*.html`) and the demo's login (`demo/login.html`), written in TypeScript and built to `dist/` (`npm run build`).

## What belongs here

Behaviour is in `src/<area>/`, its look in `css/<area>/`, with the same names on both sides (`workflow/docs/ui.md` § 4). The areas:

- `panes/`: the workspace's three columns, one folder each: `create/` (the sidebar: accounts and projects), `canvas/` (the map) and `chat/` (the chat and Current state).
- `settings/`: the Settings pages, one folder per tab, and `details/` below them.
- `shared/`: what more than one area uses: the popover box (`placePopover.ts`, `openPopover.ts`, `confirmPopover.ts`), a name edited in place (`editInPlace.ts`), the error line (`errorLine.ts`), how a date and a time are written (`dateText.ts`), and a project's order and short id (`projectOrder.ts`).
- `shell/`: the frame around the columns: their widths, the chat curtain, hover tips, a busy button.
- `user/`: what the browser remembers for the user: the active account and the theme.
- `demo/`: the public demo only: login, Log out, the map's start depth.

`src/api/` is every call to the server: one file for each route file in `app/doors/browser/routes/`, named the same in camelCase, and `request.ts`, what each call goes through. It has no look, so it has no folder in `css/`.

In `src/` itself: `index.ts` starts the workspace and wires the panes; `dataShapes.ts` the shapes of the server's answers; `ids.ts` how an id is shown. `css/style.css` pulls in every CSS file, shared before areas, and `css/tokens.css` holds the shared look.

What it needs: the API (`app/doors/browser/`), reached only through `src/api/`. What it gives: everything the user sees and does.

## Rules

- A pane does not import another pane; `index.ts` wires them. `panes/canvas/mapPane.ts` still fills the chat and installs the title rename (`workflow/TODO.md` 101).
- `shared/` imports no area; an area imports `shared/`, `shell/` and `user/`, never `settings/` or another area's files.
- Only `src/api/` calls the server, and it imports nothing outside itself but `dataShapes.ts`.
- A colour or size that should look the same everywhere is a token in `css/tokens.css`, not a value in an area file.

## In the principle's words

`app/screen/ui/` lies beyond the API portico (`workflow/docs/03-architecture.md` § 1): not a part of the backend, but what the API's way in faces. Seen from itself:

- **The hall** is `src/panes/`, wired by `index.ts`: one project shown as its map and its chat, for the user to read and change. Settings and the demo's login serve it: they choose which accounts and projects there are, and who may see them.
- **The porticos** are two, each facing one thing outside: `src/api/` faces the server, and `src/user/` the browser's storage. The browser's storage is still also reached directly, for what the screen remembers (column widths, open panels, the map's view): from `shell/columnWidths.ts`, `shell/chatColumn.ts`, `panes/chat/currentState/`, `panes/canvas/zoomAndPan/frameControls.ts` and `demo/login.ts`.
- **The front:** none. The hall names no setting; the demo's parts are in `src/demo/`.

- **Word:** a nine
- **Relative to:** `app/screen/ui/` itself
- **Test:** it names its sixes, never a three directly (Nine)
- **Held by:** `app/screen/`
- **Holds:** the areas above as sixes, each holding its files as threes. `panes/` is a six of sixes, holding the three columns; `api/` is a six, holding one three per route file. `index.ts`, `dataShapes.ts` and `ids.ts` are threes it holds directly, which the Nine test does not allow; they stay. `css/` is not a second part: it is the look of the same areas, in a mirror of `src/`.
