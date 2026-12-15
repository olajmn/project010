# center

The hall: a project kept as a persistent tree of parts, which can be read and changed. It holds a project's nodes, its tree, its changes, its record, its timeline, its current state, its chat and its ids.

What it needs: the faculties. What it gives: everything the doors, the desk and the screen do to a project.

## Rules

- It imports only `faculties/`. Eight files still import `doors/` or `desk/`; `tools/test_import_direction.py` lists them as known exceptions.
- It names no setting: not the demo, the model's provider, or the folders on the server's machine.

## In the principle's words

- **Word:** the hall
- **Relative to:** `app/`
- **Test:** The hall: the center is said in one sentence; The front: it names no side and no setting
- **Held by:** `app/`
- **Holds:** `node/`, `tree/`, `changes/`, `record/`, `chat/`, `current_state/`, `identity/` and `timeline.py`, as a six

The words are in `workflow/global-standards/STELLATA.md` and `workflow/global-standards/STELLATA_DEFINITIONS.md`; every role is in `workflow/docs/03-architecture.md` § 1.
