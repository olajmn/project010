# screen

What the app looks like where it runs: `ui/`, the pages in the browser (`ui/README.md`), and `demo/`, the public demo's login, sessions and limits (`demo/README.md`).

What it needs: Storage in `doors/disk/`, for a demo visitor's sandbox, and the API in `doors/browser/`, which `ui/` calls. What it gives: the pages, and the checks every request passes in the demo.

## Rules

- Its Python may import `center/`, `faculties/`, `doors/` and `desk/`, never `tools/`.
- `ui/` reaches the backend only through the API.

## In the principle's words

- **Word:** the front
- **Relative to:** `app/`
- **Test:** The front: the setting decides it, and the center names no side
- **Held by:** `app/`
- **Holds:** `ui/` and `demo/`, as a six

The words are in `workflow/global-standards/STELLATA.md` and `workflow/global-standards/STELLATA_DEFINITIONS.md`; every role is in `workflow/docs/03-architecture.md` § 1.
