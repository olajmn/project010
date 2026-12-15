# 03 — Architecture

How the system is put together, and the rules that keep its parts apart.

## 1. Form

How this project answers the principle in `global-standards/STELLATA.md`, in its words as `global-standards/STELLATA_DEFINITIONS.md` defines them.

`app/` is grouped by these roles, one Python package per role folder (`TODO.md` 115):

- **The hall** is `center/`: a project kept as a persistent tree of parts, which can be read and changed. The chat is kept in the hall, since the project is reached through it (an open question in `TODO.md` 115).
- **The porticos** are in `doors/`, each facing one thing outside: `browser/` (the API) the browser, `disk/` (Storage) `data/`, `model/` (Model) the language model, and `folders/` the folders on the server's machine ([[05-decisions]] #102).
- **The front** is `screen/`: the pages in `ui/`, and the public demo's checks in `demo/`. The hall names no setting: the demo's sandbox is chosen in `doors/disk/sandboxes.py`, the provider in `doors/model/`, and the hall is the same locally and in the demo.

Levels are relative to `app/`, the nine; each folder or file in a six is a three relative to it. Each role folder has a readme card with its word, its test, and what it holds.

| Part | Folder | Word | Role | Holds |
|---|---|---|---|---|
| App | `app/` | nine | the whole | the sixes below |
| Center | `center/` | six | the hall | the parts in § 3 |
| Desk | `desk/` | six | none: who is looking, and what they hold | `accounts/`, `saved_trees/` |
| Faculties | `faculties/` | six | none: rules the hall uses, naming no door | `tree_text/`, `clock.py` (the time), `budget.py` (the model's context) |
| Doors | `doors/` | six | the porticos | `browser/` (`routes/`, one file per part of the hall, and the answers), `disk/` (one file for each kind of record, and `sandboxes.py`, the folder), `model/` (`client.py` and the providers), `folders/` |
| Screen | `screen/` | six | the front | `ui/`, `demo/` |

Not parts of the app:

- `tools/` holds tools, and nothing in the app imports it. In `seed/`, `build.py` builds the demo's data through the hall, run by hand, and `replay_check.py` checks that each project's log replays to its tree ([[05-decisions]] #83). Both read and write through the hall, and call outside it only for the setting they run in: the folder (`use_folder()` in `doors/disk/sandboxes.py`) and, for the build, the clock (`use()` in `faculties/clock.py`, [[05-decisions]] #101). `test_import_direction.py` checks the direction below.
- `data/` and `demo_seed/` lie beyond Storage, Ollama and OpenRouter beyond Model.
- The setting, not a part: `app/server.py` starts the process and picks its host (localhost unless `HOST` is set); `app/Dockerfile`, `app/.dockerignore` and `app/fly.toml` build and run the public demo ([[demo]]). The three stay at `app/`'s root because Docker and Fly.io read them from the root of the build context (`app/README.md`).

The role folders import in one direction: the doors, the desk and the screen use the center, the center uses only the faculties, the faculties use no other role folder, and nothing uses `tools/`. The doors, the desk and the screen use each other, except that the doors do not use the screen. `tools/test_import_direction.py` checks this, with these imports against it listed as known exceptions:

- The hall saves and loads through Storage: 7 files in `center/` import `doors/disk/`.
- The hall sends the chat to Model: `center/chat/reply.py` and `conversation.py` import `doors/model/`. What the model is sent is built in the hall, and Model fits it to the context and sends it ([[05-decisions]] #100).
- `center/record/lifecycle.py` imports `desk/accounts/`, to write in the holding account's own log when a project is made, archived, restored or deleted.
- The API sets the demo's setting: `doors/browser/app.py` and `routes/setting.py` import `screen/demo/`.

The API reaches Storage only through the hall, except where it sets the demo's setting: `screen/demo/check.py` points Storage at a visitor's sandbox ([[05-decisions]] #98). Likewise it reaches Model only through the hall, except where it reads the setting: `GET /api/model` shows the provider, model and temperature from `doors/model/client.py` ([[05-decisions]] #99).

The UI, `app/screen/ui/`, is a thing of its own beyond the API portico, asked the same questions (`app/screen/ui/README.md`):

- **The hall** is `ui/src/panes/`, wired by `ui/src/index.ts`: one project shown as its map and its chat, for the user to read and change.
- **The porticos** are `ui/src/api/`, facing the server, and `ui/src/user/`, facing the browser's storage. Five places outside `user/` still reach the browser's storage directly (`TODO.md` 105).
- **The front:** the hall names no setting; the demo's parts are in `ui/src/demo/`, except that `panes/canvas/zoomAndPan/frameControls.ts` imports `demo/mapStartDepth.ts` (`TODO.md` 106).

Levels are relative to `app/screen/ui/`, the nine. `index.ts`, `dataShapes.ts` and `ids.ts` are threes it holds directly, which the Nine test does not allow; they stay. `ui/css/` is the look of the same areas, in a mirror of `src/` ([[ui]] § 4), not a part of its own.

| Part | Folder | Word | Role | Holds |
|---|---|---|---|---|
| UI | `app/screen/ui/` | nine | the whole | the sixes below |
| Panes | `ui/src/panes/` | six | the hall | `create/` (the sidebar), `canvas/` (the map), `chat/` (the chat) |
| API calls | `ui/src/api/` | six | portico to the server | one file per route file, and `request.ts` |
| User | `ui/src/user/` | six | portico to the browser's storage | the active account, the theme |
| Settings | `ui/src/settings/` | six | serves the hall: which accounts and projects it shows | one folder per tab, the rows, Send… |
| Shell | `ui/src/shell/` | six | serves the hall: the frame around the columns | widths, the chat curtain, tips, the busy button |
| Shared | `ui/src/shared/` | six | serves the hall: what more than one area uses | the popover box, project order |
| Demo | `ui/src/demo/` | six | the setting, not a part of the hall | login, Log out, the map's start depth |

### Readmes

A folder that holds more than one part has a readme, counted in parts, not files ([[05-decisions]] #103). These exist:

- `app/README.md`
- In `app/`, a card per role folder: `center/`, `desk/`, `faculties/`, `doors/`, `screen/`, `tools/`
- In `app/center/`: `changes/`, `chat/`, `chat/commands/`, `identity/`, `node/`, `record/`, `tree/`
- In `app/desk/`: `accounts/`
- In `app/doors/`: `browser/`, `browser/routes/`, `disk/`, `folders/`, `model/`
- In `app/screen/`: `demo/`, `ui/`
- In `app/screen/ui/src/`: `api/`, `demo/`, `panes/`, `panes/canvas/`, `panes/canvas/savedTrees/`, `panes/chat/`, `panes/create/`, `panes/create/accounts/`, `settings/`, `shared/`, `shell/`, `user/`
- In `app/tools/`: `seed/`

## 2. The layers

```mermaid
flowchart LR
    UI["UI<br/>screen/ui"] --> API["API<br/>doors/browser"]
    API --> Center["Center<br/>center"]
    Center --> Storage["Storage<br/>doors/disk"]
    Storage --> Data[("data/<br/>JSON files")]
    Center --> Model["Model<br/>doors/model"]
    Model --> Ollama(["Local model<br/>Ollama"])
```

Arrows show who calls whom; every answer returns the same way. Paths are under `app/`.

| Layer | Folder | What it does |
|---|---|---|
| **UI** | `screen/ui/` | TypeScript in the browser: shows the map and chat, sends requests |
| **API** | `doors/browser/` | The only way in: a FastAPI app (`app.py`) routes each request to `routes/`, shapes each answer, serves the page files; in the public demo, `screen/demo/` checks every request first ([[demo]]) |
| **Center** | `center/` | What a project is and what can be done to it |
| **Storage** | `doors/disk/` | The only code that reads or writes `data/` (plain JSON), or a visitor's sandbox copy of it in the public demo |
| **Model** | `doors/model/` | Talks to the language model (local Ollama; OpenRouter in the public demo), and fits what it is sent to the context with `faculties/budget.py` |

## 3. Inside the center

| Folder | What it holds |
|---|---|
| `node/` | What a node is: identity, children, rules ([[05-decisions]] #52) |
| `tree/` | Every write to a project's tree: add, remove, move, rename, paste, folder |
| `changes/` | Each map edit as a full record, replaying a log into its tree, and undo and redo ([[05-decisions]] #80, #83, #84) |
| `record/` | A project's record: made, read, renamed, archived |
| `chat/` | A chat turn, what the model is sent, slash commands, and the saved chat as a thread |
| `current_state/` | The Current state summary (shown to the user and the model) |
| `identity/` | Making ids (`ids.py`); Storage uses it too |
| `timeline.py` | A project's history, read from its saved events |

Beside the center, in `desk/`:

| Folder | What it holds |
|---|---|
| `accounts/` | The holders of projects: what can be done to an account, its own log, and which account holds a project ([[05-decisions]] #89, #90) |
| `saved_trees/` | Saving a branch as structure and inserting it again ([[05-decisions]] #54) |

The folders are named for what they do, not for the screen: the map and
the chat are two ways of showing and changing the same nodes, and
neither owns them. Each folder's readme says what it needs and gives
(`app/center/README.md`, `app/desk/README.md`).

## 4. Rules at the boundaries

- **The UI decides nothing.** It shows data and sends requests; every
  decision about a project or its nodes is made in the backend.
- **One way in, one way to the data.** Everything enters through the API,
  and only Storage touches `data/`. If data later comes from somewhere
  else, those are the two places that change.
- **Code owns state and identity; the model only assists.** Ids, the
  structure, saving, and every command are plain code. The model reads
  and answers; it never writes to the project.
- **A role is not a model.** What a model call is for and which model
  answers are separate: the model is chosen in one place
  (`doors/model/client.py`) and can be swapped there.

## 5. Where the model is used

One place, behind `doors/model/client.py`:

| Use | Code |
|---|---|
| A chat reply | `center/chat/reply.py` |

Everything else — adding and removing nodes, paste, folders, saved
trees, ids, `/add`, `/select`, `/id`, logs — is deterministic.

## 6. Principles

- **Local-first:** the real copy of the data lives on the user's
  machine.
- **Open formats:** data stays in plain, readable files where practical.
- **Replaceable infrastructure:** services and external APIs are
  dependencies, not the source of truth.
- **Privacy by design:** personal data stays local where possible.
- **Start simple:** no database, vector store, or new framework until a
  real need shows up.

## See also

- [[04-current-state]] — what is true in the code right now
- [[05-decisions]] — why it was built this way
