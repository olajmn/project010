# tools

What serves the work on the app, not part of it: `seed/`, which builds the demo's data and checks that each log replays to its tree (`seed/README.md`), and `test_import_direction.py`, the test of which role folders may import which.

What it needs: every other role folder. What it gives: the demo's data, and checks run by hand or by pytest.

## Rules

- It may import every role folder; no role folder imports it.
- The demo's image leaves it out (`app/Dockerfile`).

## In the principle's words

- **Word:** none
- **Relative to:** `app/`
- **Test:** serves the work on the thing, not its center, so it is not part of it (The hall)
- **Held by:** `app/`
- **Holds:** `seed/` and `test_import_direction.py`, as a six

The words are in `workflow/global-standards/STELLATA.md` and `workflow/global-standards/STELLATA_DEFINITIONS.md`; every role is in `workflow/docs/03-architecture.md` § 1.
