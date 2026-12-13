# Identity

Every id the app makes, made in one place (`ids.py`) and kept apart from the rest of the system.

## What an id is

An id is a random UUIDv4 and nothing else: `3f9c2a71-8b4e-4d10-a6f2-91c0e7b45d38`. It does not say what it belongs to; that is known from where it is kept (a node's id in `nodes`, an account's in `accounts.json`), and the code that makes it says what it makes (`new_node_id()`, `new_project_id()`, …). People see its first 8 characters (`3f9c2a71`), the way git shows a commit (`short_id()`; in the UI, `ui/src/ids.ts`); a view that shows an id names its kind from where it was opened.

The rest of the app treats an id as an opaque string. Nothing reads meaning from it, compares ids by size, or counts them; it only needs ids to be unique. That is why ids are made here and nowhere else: what an id looks like is decided in one file, and the system works the same whatever that is.

## What ids are made for

| For | Made by | Where it is kept | Who reads it |
|---|---|---|---|
| `node` | `new_node_id()`, called by `project/panes/canvas/edit_map.py` for every new node | each node's `id` in `current.json`; `focus_node_id` on log lines; `source.node_id` of saved trees | the map, the chat, saved trees |
| `change` | `new_change_id()`, called by `project/changes/records.py` | `change.id` on a map edit's line in `events.jsonl` | undo (`workflow/TODO.md` 54) |
| `project` | `new_project_id()`, called by `save_project()` in `storage/project_persistence.py` for a new project | the folder name `data/projects/{id}/`; `project_id` in `current.json` and on log lines; the map's top row | API paths (`/api/projects/{id}/…`), the UI, logs |
| `account` | `new_account_id()`, called by `storage/accounts_persistence.py` | `accounts.json`; `account_id` on projects, log lines, and saved trees | the UI, Settings, saved trees |

Projects are listed by `created_at`, not by id.

## What an id promises

- **It identifies one thing and nothing else.** It says nothing about when it was made, in what order, or how many came before it.
- **It is unique beyond its project and this app.** Data from several projects, devices, or other systems can sit side by side without ids colliding; no counter has to be kept in sync.
- **It is never reused.** A removed node's id is retired, not freed: it keeps meaning that one node wherever it is still named — its changes, its chat turns, the source of a saved tree.
- **It is separate from what it names.** A node's label, place, and children can change; its id does not. A copy (an inserted saved tree) is a new node with a new id.

## Older ids

Node ids were `p1`, `p2`, … until 2026-10-24. The same day ids briefly carried their kind in front (`node_…`, `project_…`), and the saved data was then converted to bare UUIDs (`workflow/TODO.md` 62). Projects and accounts had counters (`project_id` 1, 2, …, and a per-account `account_n` shown as #1, #2) until 2026-10-24. Decisions: `workflow/docs/05-decisions.md` #78, #81, #82, #87.
