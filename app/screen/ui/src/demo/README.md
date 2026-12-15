# Demo

What only the public demo has (`workflow/docs/demo.md`).

## What belongs here

- `login.ts`: the login page (`screen/ui/demo/login.html`): one shared password, then on to the workspace.
- `logoutLink.ts`: the sidebar's Log out link.
- `mapStartDepth.ts`: how many levels a map opens with in the demo.

What it needs: whether the server runs as the demo (`api/setting.ts`). What it gives: the three above, each doing nothing outside the demo.

## Rules

- A part only the demo has lives here. Outside it, `api/request.ts` sends a demo visitor whose session ended to the login page, and `panes/canvas/zoomAndPan/frameControls.ts` reads `mapStartDepth.ts` (`workflow/TODO.md` 106).

## In the principle's words

- **Word:** a six; no role word fits: it is a setting the hall can stand in, not a part of the hall (The front)
- **Relative to:** `app/screen/ui/`
- **Test:** the hall names no setting (The front); not met where `frameControls.ts` imports `mapStartDepth.ts`
- **Held by:** `app/screen/ui/`
- **Holds:** its files, as threes
