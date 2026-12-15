# TODO

What is being worked on (**Active**), what the user has chosen to come
next (**Priority**), what is decided but not started (**Queue**), what is
not decided (**Ideas**), the last finished items (**Done**), and dual
code (**Parallel paths**). What is true now is in
`docs/04-current-state.md`. How an item moves and how it is written is
at the end.

## Active

One item at a time.

115. **`app/` by role, tried in a worktree**
    - Kind: Step
    - Status: agreed
    - From: the conversation of 2026-12-15; takes in the idea
      "`app/backend/` grouped by role"
    - Open: whether the chat is part of the hall or a faculty (in
      `project010-rust-core` it is a faculty; here the brief makes the
      project reachable through the chat, so the sketch keeps it in
      the hall)

    `app/` grouped by the principle's roles as `project010-rust-core`'s
    `crates/` is, to see the project with the same clarity before
    choosing it. Grouping only: no new code, no `domains/` or
    `routing/`, since there is one domain. Tried on the branch
    `app-by-role`, outside `stellata-form`; kept as a Step of its own
    if chosen, removed if not. From step i. e. on, the branch is
    checked out in the project folder itself, so the editor shows it;
    the worktree is removed, and `git switch stellata-form` goes back.
    Done when the branch's tree can be opened and read, its checks
    pass, and the user has chosen. The sketch, from the files as they
    are:

    - `center/` (the hall): `node/`, `tree/` (`edit_map.py`),
      `changes/`, `record/`, `timeline.py`, `current_state/`, `chat/`,
      `identity/`
    - `desk/` (who is looking, and what they hold): `accounts/`,
      `saved_trees/`
    - `faculties/` (rules the hall uses, naming no door): tree as text
      both ways (`tree_as_text.py`, `text_to_tree.py`), `clock.py`,
      `budget.py`
    - `doors/` (the porticos): `browser/` (today's `api/` without
      `folder/` and `demo/`), `disk/` (`storage/`), `model/`,
      `folders/` (`api/folder/`)
    - `screen/` (the front): `ui/` (today's `app/ui/`), `demo/`
      (`api/demo/` and `ui/src/demo/` together)
    - `tools/` (serves the work): `seed/`

    i. The worktree and its branch; the backend and `ui/` moved,
       imports rewritten, pytest, mypy and `project_check` passing.
       `ui/src/demo/` stays inside `ui/`: moved into `screen/demo/` it
       would lie outside `tsconfig.json`'s root and break the build.
       a. The worktree `../project010-by-role` on branch
          `app-by-role`, from `stellata-form`; `app/.venv` linked;
          this item in Active.
       b. Files moved with `git mv` as the sketch says; an
          `__init__.py` per role folder; the readmes of `backend/`,
          `project/` and `api/` removed, to return as cards in iii.
       c. Imports, `parents[...]` paths and `conftest.py` rewritten.
       d. `server.py`, `pyproject.toml`, `Dockerfile`, `.gitignore`;
          also `app/.dockerignore`, which names `ui/` paths. The image
          leaves out `tools/`, which nothing it runs imports.
       e. `app/` read calmly in the editor, with no file moved:
          `.zed/settings.json` hides the tools' caches (`.mypy_cache`,
          `.pytest_cache`, `.ruff_cache`, `__pycache__`) beside Zed's
          own defaults. Zed has no file nesting, so the loose files
          stay as they are.
       f. `workflow/tools/`: `project_check.py`,
          `check_code_structure.py`, `docs_lint.py`, `docs_check.py`.
       g. Old paths in docstrings, readmes, `app/README.md`,
          `docs/04-current-state.md`; `05-decisions.md` kept as
          history, `03-architecture.md` left to iii.
       h. pytest, ruff, mypy, `project_check`, `tsc`, and the server
          started once.
       i. Checked against this plan; the files changed beyond import
          lines reviewed (`REVIEW.md`).
    ii. A test of the import direction: the doors and the screen use
        the center, the center uses only the faculties, nothing uses
        the tools. The imports against it are listed as known
        exceptions, not removed, which would be new code: 8 files in
        `center/` importing `doors/` or `desk/`, and 2 in
        `doors/browser/` importing `screen/`; removing them is a later
        Step's work. What each role folder may use:
        - `faculties/`: only itself
        - `center/`: `faculties/`
        - `doors/`, `desk/`, `screen/`: `center/`, `faculties/` and
          each other, except `doors/` using `screen/`
        - `tools/`: every role folder; no role folder uses `tools/`
        a. This item: the answer for ii and the rule above.
        b. `app/tools/test_import_direction.py`: each `.py` in the six
           role folders read with `ast`, tests included; each import
           checked against the rule; the exceptions listed in the file,
           and each checked to still exist.
        c. The test seen failing once, with one exception taken out.
        d. pytest, ruff, `check_code_structure` and `project_check`.
        e. Checked against this plan; the new file reviewed
           (`REVIEW.md`); `docs/04-current-state.md` if it names the
           tests.
    iii. A readme card per role folder, as `project010-rust-core`'s;
         `docs/03-architecture.md` § 1 in the worktree. Each card says
         first, in plain words, what belongs in its folder and what the
         folder may import (ii), then the principle's word, relative to
         `app/`, as `global-standards/FORM.md` § 2 asks. The chat stays
         in the hall, as the sketch has it, until iv.
         a. This item: iii's small steps.
         b. A `README.md` in `app/center/`, `desk/`, `faculties/`,
            `doors/`, `screen/` and `tools/`.
         c. `docs/03-architecture.md` § 1: the hall, the porticos and
            the front in the role folders; a table of them, `app/` the
            nine; what is not a part; the import direction and its
            exceptions; the UI's paths under `app/screen/ui/`; the list
            of readmes.
         d. `docs/03-architecture.md` § 2 to § 5: the paths; § 3 the
            inside of `center/`, with `accounts/` and `saved_trees/` in
            `desk/`.
         e. The project searched for references to what c and d
            changed and to the removed readmes; `05-decisions.md` kept
            as history.
         f. `project_check`, `docs_lint` and `docs_check`.
         g. Checked against this plan; the files reviewed (`REVIEW.md`);
            `docs/04-current-state.md` if something there no longer
            holds.
    iv. Shown to the user; chosen or dropped.

## Priority

What the user has chosen to come next, one line each, in order: the
first is taken next. Only the user puts an item here. The item in Active
is marked `(active)`; when it is done, its line is taken out.

- 115 — `app/` by role, tried in a worktree (active)
- 116 — Every source file the same to look at
- 80 — Settings: rows, Archive, and details pages

## Queue

Every item that is decided, grouped by area. An item not in Priority
waits until it is chosen.

### Interface

80. **Settings: rows, Archive, and details pages** (Step) — third part
    of the user-experience pass: where things sit and how one moves
    through them. The app now has enough functions that the interface
    needs the same care as the code. The sidebar part is done
    ([[05-decisions]] #92); no solution is chosen for the points below.
    1. **Row actions are everywhere (Directory, Archive).** Each row
       right-aligns its own actions, so Rename, Send…, Restore, Delete,
       and Details do not line up from row to row, and the red Delete
       sits mid-row on almost every line. Options noted earlier: Rename
       and Delete move to the details page, leaving Send… and Details in
       the lists (as #88 moved ids and logs there); or Delete stays grey
       like the others and turns red only on hover and in its
       confirmation.
    2. **Archive is one long, hard-to-scan list.** Accounts and projects
       mix in one list; each row carries a long line of facts ("project
       · Open · held by account 48492dc8 · made … · changed …"); an
       archived account's projects appear as separate rows marked Open;
       and the same name can appear twice (two "New project 3").
    3. **Details pages read like raw data.** The facts are right and
       belong there, but "Kind: account", the full id, and the dates as
       a plain table are hard to care about; the same holds for a
       project's rows in Directory. A project's log says "Renamed ·
       Renamed: POKER HANDS → poker" (the word twice). Discussed, not
       decided: ids are central to the system and should show, but by
       what they do rather than as raw rows — one short-id badge
       wherever a thing appears (map, sidebar, details, log, Archive);
       the badge staying put through a rename or a Send…, and telling
       two same-named things apart; the full id on hover or copy; one
       sentence saying every thing keeps its id for good.
    4. Done (104 ii e): `settings/rows.ts` § 2, the dates and a
       project's state, is now `settings/formatting.ts`.

101. **The panes wired together in `index.ts`**
    - Kind: Step
    - Status: raised
    - From: 96

    `canvas/mapPane.ts` `render()` fills the chat
    (`chatPane.fillProject()`, with callbacks into the map's rows), sets
    the chat's placeholder from `chat/focusPath.ts`, and installs
    `create/renameProject.ts` on the title. Done when each pane draws
    only itself and `index.ts` wires them together. A redesign of
    `render()`, not a move, so split from 96.

102. **A project listed under an account that does not hold it**
    - Kind: Bug
    - Status: raised
    - From: 96 (checked in the running app)

    The sidebar listed "poker" under John Doe, while Settings →
    Directory shows it held by account 752f8233. Not yet known whether
    the sidebar keeps the open project from another account, or the
    list itself is wrong (`panes/create/projectsForAccount.ts`,
    `accounts/projectList.ts`). Done when the sidebar lists only the
    active account's projects, or the reason it does not is written
    down.

105. **The browser's storage reached only through `user/`**
    - Kind: Step
    - Status: raised
    - From: 104

    `ui/src/user/` is the UI's way in to the browser's storage
    (`app/ui/README.md`), but five places outside it use the storage
    directly, for what the screen remembers: `shell/columnWidths.ts`,
    `shell/chatColumn.ts`, `panes/chat/currentState/`,
    `panes/canvas/zoomAndPan/frameControls.ts` and `demo/login.ts`.
    Done when only `user/` uses the browser's storage.

106. **The map does not import `demo/`**
    - Kind: Step
    - Status: raised
    - From: 104

    `panes/canvas/zoomAndPan/frameControls.ts` imports
    `demo/mapStartDepth.ts`, so the hall names the setting it stands in
    (The front). Done when `index.ts` passes the start depth in, or
    another way is chosen and written down.
112. **The map's old names in the UI**
    - Kind: Step
    - Status: raised
    - From: 107 ii.

    Code and classes keep names of screens and words that are gone:
    `progress-menu` and `progress-name-input` (U7, U17), "bead",
    "plan", "pole", "grain" and the node menu's action ids (U28, U33),
    and `renameProject.ts`'s browser `title` (U17). The name "user"
    stands for no name in `userLabel()` and Settings (U5, U36). Done
    when the code and `ui/css/` use the page's words, and an unnamed
    account is told by something other than its name.
114. **Message rows styled twice**
    - Kind: Step
    - Status: raised
    - From: 113 iv.

    `css/panes/chat/conversation.css` and § 2 of
    `css/panes/chat/agent-chat.css` both style `.message`. The rows are
    drawn only inside `.project-chat`, where `agent-chat.css`'s rules
    outrank the others, so `conversation.css` is likely dead. Done when
    the running chat shows which rules apply, and the unused ones are
    gone.

### Backend and code

77. **Everything is held, and projects are nodes** (Step, **parked**
    2026-10-26 for the user-experience pass; next large step) — a
    small rule with a wide reach: nothing exists without a holder, and a
    project is the same kind of thing as a node. The pitch stays (a
    workspace for the structure of projects); this adds a layer: an
    account becomes a workspace where things can be copied, moved, and
    put together freely, each keeping its own identity. Three kinds of
    thing stay apart throughout: holders (accounts), things (nodes and
    projects), and events (changes, the log's lines). A change is never
    a node: a node can change, an event is history that does not; each
    event records who made it. Bare ids (#87) and the node names (#86)
    already fit; stages 1 and 2 barely touch today's change records,
    replay, and undo. Planned 2026-10-24, in stages, each usable on its
    own.
    1. **Everything is always held.** Done: a project always has an
       account, archived means laid away ([[05-decisions]] #89), and
       an account keeps its own log of what it has had (#90).
    2. **A project is a root node.** Project and node become the same
       kind of thing in code and data: a project is a node with no
       parent, held by an account. A decision in `05-decisions.md`, and
       a line in `docs/02-product.md`.
    3. **Moving across.** A node, or a whole project, can move under a
       node in another project, keeping its id and its history; copying
       still makes new ids (as saved trees do). The history follows the
       node rather than the project folder (the largest change), and a
       move that would put a node inside itself is refused. A thing may
       be held by a node; following the holders upward always ends at
       an account. What it means for today's code: a new change record
       for moving under another parent (today's move only reorders
       siblings), and the log kept per account or workspace instead of
       per project folder, so replay, undo, the chat's change lines, and
       the details pages' logs read that log; the code that reads a log
       mostly stays, where the log lives moves. Open: who holds a
       project once it is inside another one.
    4. **The workspace.** An account's things can be pasted, moved, and
       put together freely across what are projects today.
67. **A real database** (Step, not needed yet) — when JSON files stop
    being enough, and what replaces them.
    1. **Today:** JSON files under `app/data/`: per project a
       `current.json` (the project now) and an `events.jsonl` that only
       grows, and per account an `events.jsonl` of what it has had
       (TODO 77, part B). Only `backend/storage/` reads or writes them
       ([[03-architecture]] § 4), and "no database until a real need
       shows up" (§ 6).
    2. **What makes it needed:** several writers on one project at once
       (more users, or tabs; the files have no locking, so one save can
       overwrite another); questions across much data (every change in
       every project last week); size (thousands of projects, very long
       logs). None applies yet: one user locally, and a separate copy
       per demo visitor.
    3. **The target:** SQLite in the app, still one local file, so the
       data stays on the user's machine; a server database (e.g.
       PostgreSQL) only if it becomes a hosted service with many users.
    4. **What does not change:** changes appended to a log beside a
       current state; UUID node ids (#78), which can be keys as they
       are; only Storage knowing how data is kept.
    To decide when it comes: the tables, moving the existing data, and
    what a demo sandbox copies.
68. **Frontend framework** (Question) — React or Svelte
    (stays web and TypeScript), or Flutter as a new project on the same
    API. Either way the frontend is rewritten.
116. **Every source file the same to look at**
    - Kind: Step
    - Status: agreed
    - From: the conversation of 2026-12-15, after 115 i. h.
    - After: 115, since the paths below are its role folders

    `check_code_structure.py` finds nothing, yet the files differ in
    two ways the standard does not settle: 18 Python files frame each
    section comment with `# =====` lines, and a module docstring opens
    with `"""` alone on its line in 57 files and `"""Text` in 51.
    `docs/auth-plan.md` still plans `backend/auth/` and
    `backend/storage/users_persistence.py`. Done when one form is the
    rule, the checker holds it, and every file follows it.

    i. `_CODE_STRUCTURE.md`: a section starts with its comment alone,
       no rule lines; `check_code_structure.py` checks it, with
       `--self-test`.
    ii. The frames taken out of the 18 files.
    iii. One opening for a module docstring, `"""` alone on its line,
         as a rule the checker holds; the files that differ rewritten.
    iv. `docs/auth-plan.md`: `backend/auth/` to `desk/auth/`,
        `backend/storage/users_persistence.py` to
        `doors/disk/users_persistence.py`.
    v. Checks and review (`REVIEW.md`).
108. **The event names in one place**
    - Kind: Step
    - Status: raised
    - From: 107 ii.

    Each event name is known in five places: `timeline.GROUPS`,
    `build_current_state._TALLY_WORDS`, `changes/describe._VERB`,
    `changes/replay.MAP_EDITS` (B22) and `settings/details.ts`'s
    `withAccountNames()` (U39); `suggested` and `chat_added_nodes` are
    kept though nothing writes them (B21). Done when a new event is
    added in one place.
109. **One word each for sending, owning and archiving**
    - Kind: Step
    - Status: raised
    - From: 107 ii.

    Sending a project to an account is user, owner and account in code,
    route and log (B18, B36, U3, U37's Send…); archiving is `cancelled`,
    `archived` and `/cancel` (B17, B36, U37), and an account's Delete
    calls `archiveAccount()`. `ProjectView.created_at` is the last change
    (U38). `cancel_project()` and `restore_project()` are one function
    (B17). Done when each act has one word from the route to the page,
    and the stored data still reads.
110. **Logging in the backend**
    - Kind: Step
    - Status: raised
    - From: 107 ii.

    Errors and an over-long prompt reach the terminal as
    `print("(debug: …)")` (B31, B35); the backend has no logging. Done
    when they are logged, and the way is a convention in
    `CONVENTIONS.md`.
111. **The request shape from before FastAPI**
    - Kind: Step
    - Status: raised
    - From: 107 ii.

    `demo/check.py`'s `guard()` answers through a
    `BaseHTTPRequestHandler`-shaped object that `demo/middleware.py`
    builds (B40); `ui/src/api/request.ts`'s `httpErrorMessage()` reads
    the old server's HTML error page (U2), and each of the 25 calls in
    `ui/src/api/` repeats the fetch and turns an error into a message
    in one of three ways (U1). Done when the guard answers as FastAPI
    does, and the UI has one fetch helper.

### Map and nodes

81. **A renamed node can sit under the chat** (Step, later) — the chat
    lies over the map past the map's floor ([[05-decisions]] #91), so
    the field for a node's name can be partly hidden while typing. The
    map could scroll that node into view.
72. **Node id follow-ups** (Step, when needed) — ids are random UUIDv4
    since 2026-10-24 (#78, `app/backend/project/node/README.md`). Open:
    a node's details on the node itself (its ⋯ menu on the map: id,
    path, when made, its changes), the way 75 does it for projects and
    accounts; a Settings overview of every node's id (was 49) — purpose
    not decided; most likely an inspection list for development
    (project, short id, label, path), not a feature for users; a check that walks
    `data/projects/*/` for duplicate ids and references to ids that
    never existed; which side mints ids if another app shares the data.
53. **`/select` gives no hint when it fails** (Step) — matching stays
    exact on purpose; the reply should say where a name actually sits,
    or suggest the closest name for a typo
    (`chat/commands/node_path.py`).
45. **Copy one branch as ASCII** (Step) — Copy as ASCII
    (`copyAsText.ts`) always copies the whole tree. Add Copy branch to
    the node ⋯ menu, or copy only the selected subtree. Not a chat
    command ([[05-decisions]] #48).
51. **Saved trees follow-ups** (Step, when needed) — rename a saved
    tree; a library view outside the picker; unassigned projects share
    one library ([[05-decisions]] #54).
57. **Line the map up with the dot grid** (Step, later) — indent and
    row height (`spacing.ts`, `map.css`) are in `rem`, independent of
    the dots (`dotGrid.css`). Pick one base unit and make indent, row
    pitch, and dot spacing whole multiples of it. Layout change, not
    CSS only.

### Chat

63. **What the chat can read** (Question) — one plan for how the
    chat reads more over time; nothing here is started. How it reads
    today, and the rules every step keeps: `docs/chat.md`.
    1. **Today:** every label, every change, a selected node or day, and
       the last 20 turns, built by fixed rules (#75-#77).
    2. **A history too large for the context:** for example a summary
       of older changes, sent instead of them.
    3. **Content behind a node** (documents, PDFs, long notes): it will
       not all fit, so the chat has to pick the parts a question needs
       (retrieval / RAG). Needs nodes that carry more than a label
       (Ideas: Node types and fields).
    4. **Showing what it read:** a light "Looking at…" indicator while
       it works, and later a short line from the backend on what was
       actually sent. Matters most at step 3, where the pick can be
       wrong.
    5. **The 20-turn cap:** still open.
69. **Does the structure help the chat?** (Question) — the README's
    central claim is untested. Ask about 10 realistic questions on a
    demo project with and without the structure and history, and score
    the answers side by side. Findings go in `docs/01-research.md`.
    Now that what the model is sent is exact (`docs/chat.md`), a test
    measures the model, not gaps in the prompt.
38. **Changes on the map** (Step, parked) — a day in Current state
    already selects its changes for the chat ([[05-decisions]] #62), and
    the model reads which nodes each change touched (#85). Open:
    highlight the nodes touched that day on the map.

### Demo and login

76. **Times written by the server use the server's time zone** (Bug)
    — times are saved in UTC, and the browser shows them in local time,
    but text made on the server (Current state's "Last change", the
    changes the chat's model reads, `project/current_state/build_current_state.py`)
    uses the server's own zone. On Fly.io that is UTC, so the demo is 2
    hours early in Norway; locally the server is this Mac and is right.
    Options: set `TZ = "Europe/Oslo"` in `app/fly.toml` (one line, every
    visitor sees Norwegian time; check the image has time zone data), or
    the browser sends its zone and the server uses it (each visitor sees
    their own time).

58. **Login** (Step, **paused** by [[05-decisions]] #70) — one user
    signs in and manages several accounts. Plan: `docs/auth-plan.md`;
    branch `auth`.
60. **Demo limits** (Question) — whether the caps fit real use
    (`app/backend/api/demo/settings.py`, [[demo]]).
61. **Zero data retention for the demo's chat** (Question) — whether to
    require ZDR at OpenRouter ([[05-decisions]] #70).
82. **The demo's large project lags when opened wide** (Question) —
    with many of Building Project's 156 nodes shown, the map lags;
    with levels hidden it is smooth. A first visit should not start
    with lag. Open: open the demo's projects fewer levels deep
    (`ui/src/demo/mapStartDepth.ts` already picks a depth), make
    drawing many nodes cheaper, or both.

## Ideas (not decided)

Not planned and not built. Moving one into the Queue is a deliberate
choice.

- **Add folder in the browser** — a folder chosen in the page
  (`<input webkitdirectory>`) instead of a dialog on the server's
  machine, so Add folder would work wherever the server runs, the demo
  too. The browser gives names and relative paths only, so nodes would
  lose their absolute path ([[05-decisions]] #102).

- **Time, from the agent idea** — questions from when the app was meant
  to be an agent that follows the user over time, not part of the map
  and chat today: what a session or visit is, to say "since last time"
  (build on `created_at` in project history, not server starts; was
  27), and how recurring open-ended commitments ("10 push-ups a day")
  would fit (was 17). Related: Queue 89.
- **Larger domains** — a second capability beside Project, memory,
  acting, and background behavior (was 9–11, 13, 14). Reading documents
  and knowledge (RAG) is part of Queue 63.
- **Node types and fields** — a node could carry a type and structured
  fields, not only a label and children (cf. Tana; `docs/01-research.md`).
- **More than one parent** — the tree would become a graph; the node
  model stays, the relation rule changes (`docs/00-brief.md` § 2).
- **`/suggest`** — the model proposes children in the chat and the user
  adds them (model-proposed children were removed, [[05-decisions]] #60,
  #63; was 12).
- **A chat command that re-reads the project** — a product twin of this
  repo's `/full-check`, under `chat/commands/` (was 39).
- **2D box-diagram import** — paste reads indented outlines only
  (`text_to_tree.py`); box diagrams need another path (was 25).
- **Export / share a structure** — a branch or project as a file others
  can open.
- **Sync across devices** with end-to-end encryption, the local copy
  staying the real one (`docs/03-architecture.md` § 5).
- **Other front ends on the same data** — the node data is portable.
- **Frosted glass as a material** (tried 2026-09-29) — barely visible
  over the calm backdrop, and the blur under the top strip competed with
  its controls. Worth another try only with a livelier backdrop; the
  sketch `glass-sketch.html` (git-excluded, repo root) has the knobs.
- **One log across all accounts** — what happened everywhere, newest
  first ("John Doe · Sent · …", "account … · Archived"), as history
  only, apart from Archive (which lists things to act on). #88 removed
  the last such feed (All activity) so each log is read through the
  account or project it belongs to; bringing one back reopens that.
- **Smaller always-loaded instructions** — `CLAUDE.md` imports
  `AI_COLLABORATION_GUIDE.md`, `CONVENTIONS.md` and `COLLABORATION.md`,
  so every request carries them; the writing and code guides are given
  by the hook before a write instead (83). Left: move the Weak/Better
  examples out of the imported files, and remove what is said twice
  (`COLLABORATION.md` vs `AI_COLLABORATION_GUIDE.md`). A rule that is
  not loaded is not followed, so what must always hold stays imported.
- **First lines that have outgrown their files** — found by 88's and
  91's whole-project looks; the rest were fixed by 98, 99 and 104:
  `project/node/tree_as_text.py` holds the lookups `find_path()` and
  `find_node()`, not taken by 91; `api/answers_to_browser.py` says "a
  simulated user" but also shapes accounts and saved trees.

## Done

Newest first. The ten newest lines give the context of what was just
done; when a line is added, the oldest leaves, and older lines are found
in git. Items finished before 2026-12-13 left this file without a Done
line; their history is in `docs/05-decisions.md` and git.

- 113 — 2026-12-15 — `_CODE_STRUCTURE.md` taken in. Every source file
  in `app/backend/` (tests included), `app/server.py`,
  `workflow/tools/`, `app/ui/src/` and `app/ui/css/` has a Contents
  block, one name per line, and numbered sections that match it;
  `tools/check_code_structure.py` checks it, and `project_check.py`
  runs it ([[05-decisions]] #104). A CSS file of only `@import` rules
  needs no block. The review moved the doubled message-row styles to
  114.
- 107 — 2026-12-14 — The whole codebase at file level. Every source
  file in `app/backend/` and `app/ui/src/` read in full and asked
  `REVIEW.md`'s questions; 40 backend and 40 UI findings (B1-B40,
  U1-U40, as 108-112 name them: `git show ca80e42:workflow/TODO.md`),
  fixed in steps a. to p. by theme, or moved to 108-112. Among them: one
  choice of the active account (`user/activeAccount.ts`); a saved
  tree deleted only from its project's account; Storage's JSON files
  written once (`storage/json_file.py`); the popover box, the pointer
  drag, the edit in place, the error line and the date text each
  written once (`shared/openPopover.ts`, `shell/pointerDrag.ts`,
  `shared/editInPlace.ts`, `shared/errorLine.ts`,
  `shared/dateText.ts`); chat turns framed by node id only; the
  chat's column as `shell/chatColumn.ts`. Checked with
  `workflow.tools.project_check` (no problems), 186 tests passed,
  `tsc --noEmit` clean. The last review found P7 in § Parallel paths
  stale, old names in `showOnlyThis.ts` and a long docstring line in
  `chat_thread.py` (fixed); missing Contents blocks and seven CSS
  files go to 113. Not checked in the running app: the popovers, the
  column and panel drags, the edits in place, the error lines and the
  times.
- 104 — 2026-12-14 — The whole codebase through the principle. Every
  folder in `app/` asked the method's three questions; which folders
  get a readme, and its form, settled as [[05-decisions]] #103.
  Readmes added in `backend/`, `api/`, `api/routes/`, `api/demo/`,
  `storage/`, `model/`, `project/chat/commands/` and twelve folders
  under `ui/src/`, with the `__init__.py` docstrings cut to one line;
  `app/ui/README.md` names the UI's hall (`src/panes/`) and its ways in
  (`src/api/`, `src/user/`); [[03-architecture]] § 1 covers `app/ui/`
  as it covers the backend and lists every readme. First lines fixed in
  `index.ts`, `collapseToRail.ts`, `columnWidths.ts`, `projectOrder.ts`
  and `model/client.py`; 80.4 done (`settings/formatting.ts`).
  `record/resolver.py` and `project/timeline.py` judged two roles, not
  one twice. Checked with `workflow.tools.project_check` (no problems),
  185 tests passed, `tsc --noEmit` clean; the reviews found ten small
  text faults (fixed). Not checked in the running app: Settings' dates
  and states after the move. Raised: 105 (the browser's storage
  reached outside `user/`) and 106 (the map imports `demo/`); 101 stays
  its own item.
- 98 — 2026-12-14 — The demo's setting kept together, and `app/`'s
  readme. `Dockerfile`, `.dockerignore` and `fly.toml` stay at
  `app/`'s root, since Docker and Fly.io read them from the root of the
  build context; moving them could only be checked by a deploy of the
  live demo. [[03-architecture]] § 1 names them with `server.py` as the
  setting. `login.html` moved to `ui/demo/login.html` (address
  `/demo/login.html`), with `LOGIN_PAGE`, the tests, `request.ts`,
  `logoutLink.ts`, the Log out link, the `Dockerfile`'s `COPY`,
  `ui/README.md`, [[demo]], [[04-current-state]] and P9 following.
  `app/README.md` now says what belongs in `app/`, its rules and the
  principle's words. Checked with `workflow.tools.project_check` (no
  problems), 185 tests passed, `npm run build` clean; the review found
  `pyproject.toml`'s pytest settings missing from the readme (added).
  Not checked: the image build, until the next `fly deploy`. The
  whole-project look found a stale comment and first line in
  `user/activeAccount.ts` (fixed), `settings/rows.ts`'s second job
  (80.4), and the old browser key in `activeAccount.ts` (P11).
- 103 — 2026-12-14 — The folder dialog and the walk in the API. The
  dialog, the walk, its rules and its test moved from
  `project/tree/add_folder/` to `backend/api/folder/`, with its readme;
  `/api/choose-folder` moved to `routes/setting.py` (`chooseFolder()`
  to `ui/src/api/setting.ts`), and the folder route walks the path and
  hands `import_map_folder()` a forest ([[05-decisions]] #102). The
  hall reads no disk and imports nothing from the API.
  `project/tree/README.md`, [[03-architecture]] § 1 (which also still
  listed 96 and 99 as not fitting), [[04-current-state]] and the Ideas
  entry on readmes follow. Checked with `workflow.tools.project_check`
  (no problems), 185 tests passed, `tsc --noEmit` clean, and in the
  running app: a project made from a folder. The review and the
  whole-project look found nothing.
- 95 — 2026-12-14 — The folder dialog in the server process.
  Answered: the dialog, the walk and its rules move to `api/folder/`,
  and the hall gets a forest of names and paths ([[05-decisions]]
  #102). The move is Queue 103; a dialog in the browser is in Ideas.
- 99 — 2026-12-14 — The routes split by the hall's parts.
  `backend/api/routes/` holds one `APIRouter` file per part:
  `record.py` (with the timeline), `tree.py`, `changes.py`,
  `saved_trees.py`, `chat.py`, `accounts.py` (with a project's user),
  `setting.py` (session and model, the setting), and `common.py`
  (`fail()`, `text()`, `clean()`, `load_project()`, `map_change()`);
  `api/app.py` keeps the app, the demo middleware, the error handlers,
  the routers and the page files. `ui/src/api.ts` is `ui/src/api/`
  with the same names in camelCase and `request.ts`; the 20 importing
  files changed directly. `api/__init__.py`, `server.py`,
  `app/ui/README.md` (`api/` a six, its import rule), [[03-architecture]]
  § 1, [[04-current-state]], [[chat]] and [[auth-plan]] follow. Beyond
  the plan: `clean()` into `common.py` (three route files use it), a
  stale `ui/dist/api.js` deleted. Checked with
  `workflow.tools.project_check` (no problems), 185 tests passed,
  `npx tsc --noEmit`, `npm run build`, and in the running app by the
  user: add, remove, undo, chat, Archive. The review's four wording
  findings fixed. The whole-project look stands from 93: only moves
  and imports since.
- 96 — 2026-12-14 — Shared UI pieces out of the panes.
  `placePopover.ts`, `openPopover.ts`, `confirmPopover.ts`,
  `projectOrder.ts` and `defaultNames.ts` are in `app/ui/src/shared/`;
  the popover box's CSS is in `css/shared/popover.css` and
  `css/shared.css` is `css/shared/chrome.css`, both pulled in before
  the areas. `app/ui/README.md` names the areas and what may import
  what; [[ui]] § 4, [[04-current-state]] and P7 follow. Beyond the
  plan: a duplicate Remove rule dropped in the move; with shared CSS
  first, the account switcher's own `min-width: 12rem` now applies
  (wider than before). The panes' wiring became 101; a project listed
  under the wrong account, seen while checking, became 102. Checked
  with `npx tsc --noEmit`, `npm run build`,
  `workflow.tools.project_check` (no problems), and in the running app
  by the user: the account switcher and Send…; the ⋯ menu and + Add
  share their rules. The whole-project look stands from 93: only moves
  and imports since.
- 93 — 2026-12-14 — One clock. `storage/clock.py` holds `now()`,
  `now_utc()` (out of `paths.py`) and `use()`, a ContextVar as with the
  folder ([[05-decisions]] #101); the three Storage files that stamp
  times, `chat/reply.py` and `accounts/account_log.py` read
  `now_utc()` there, and `build_current_state.py` reads `clock.now()`
  in place of `datetime.now()`. `seed/build.py` sets it with one
  `use()` and its `_use_clock()` is gone; `test_build.py` checks the
  real clock is back. Docstrings, `seed/README.md`,
  [[03-architecture]] § 1, [[04-current-state]] follow. Checked with
  `workflow.tools.project_check` (no problems), 185 tests passed,
  `docs_lint.py`; the review found nothing to fix, and the
  whole-project look found no outgrown first line beyond those in
  § Ideas. 76 (the server's time zone) is left; its fix now touches
  one place.
- 100 — 2026-12-14 — What the model is sent moves into the hall.
  `conversation.py`, `chat_prompt.py` and `test_conversation.py` are in
  `project/chat/`, `budget.py` and its test in `model/`, and
  `model/brief/` is gone ([[05-decisions]] #100); nothing under
  `model/` imports `backend.project`. Imports, docstrings,
  `chat/README.md`, [[03-architecture]] § 1, [[04-current-state]],
  [[chat]] and [[02-product]] follow. Beyond the plan:
  `project/README.md` (Model's users, what `chat/` holds) and
  [[03-architecture]] § 2 and § 3 (Model's row, `chat/`'s row).
  Checked with `workflow.tools.project_check` (no problems), 185 tests
  passed, `docs_lint.py`. The review found "the chat brief" in
  `node/tree_as_text.py` (fixed); the whole-project look waits for the
  end of 93 to 99, with the idea of grouping `app/backend/` by role.

## Parallel paths

Dual code is allowed; **unnamed** dual code is not. Update this table
when a path is deleted, rewired, or reclassified.

| # | Pair | Status | Where |
|---|---|---|---|
| P4 | Tree as text: indented labels vs ASCII tree | Deliberate, one per side | `project/node/tree_as_text.py` (`tree_lines()`, for the model) vs `ui/src/panes/canvas/copyAsText.ts` (clipboard); same walk, the model side cannot run in the browser and the clipboard should not need a server round trip |
| P5 | Event kind → word: Logs titles vs day tally | Deliberate, different grain | `project/timeline.py` `GROUPS` ("Map") vs `project/current_state/build_current_state.py` `_TALLY_WORDS` ("added", "removed", "imported"); a new event type goes in both, or it shows as Other / other |
| P8 | Chat model call: local Ollama vs hosted OpenRouter | Deliberate, one per environment | `backend/model/client.py` `send_chat()` picks one by `CHAT_PROVIDER`: `ollama.chat()` (default) or `openrouter.chat()` (public demo, [[05-decisions]] #70). Same model, temperature, and no-reasoning setting on both; a change to one (e.g. a new option) must be made in both |
| P9 | Default theme: page script vs `theme.ts` | Deliberate, the script prevents a light flash | Every page in `app/ui/` (`index.html`, `settings/*.html`, `demo/login.html`) sets `data-theme` in a small inline script before the CSS loads; `src/user/theme.ts` `getTheme()` decides the same default for the code. Dark unless the user chose light: a change to the default goes in both |
| P10 | Short id for display: Python vs TypeScript | Deliberate, one per side | `backend/identity/ids.py` `short_id()` (the `/id` command) and `ui/src/ids.ts` `shortId()` (the map, Settings) both drop the kind and keep 8 characters (`SHORT_LENGTH`); the page shows ids without asking the server. A change to the length or form goes in both |
## How an item moves

Ideas → Queue → Active → Done. An item can also go back (Queue → Ideas),
be split in two, or be taken into another. Each move is a deliberate
choice.

An idea has no number; it is named by its name. It gets a number when it
moves to Queue: one higher than every number used before, in this file
or in its git history. Numbers are ids, not rank, and are never used
twice. An item that is dropped without being done gets a Done line that
says so, so its number is never lost.

An item in Queue is put in Priority, as `- N — Name`, when the user
chooses it. The item in Active stays in Priority, marked `(active)`,
until it is done.

A Question is done when it is answered. A choice goes to
`docs/05-decisions.md`, a finding to `docs/01-research.md`, and the
Steps it leads to become items of their own.

## How an item is written

An item in Queue or Active has three parts, in this order: its fields
(the state), a short paragraph on what it is and when it is done (the
content), and its steps (the plan). Items written
before 2026-12-13 keep their older form (kind in brackets, numbered
points) until they are next worked on.

**The fields.** Kind and Status are always written; the others only
when they have something in them.

- **Kind:** Bug, Question (something to work out) or Step (something to
  build or change).
- **Status:** *Raised*: noticed. *Proposed*: a way forward is suggested,
  not agreed. *Agreed*: the user has said yes.
- **From:** where the item was raised.
- **After:** what must be finished first.
- **Open:** the questions still left inside the item.

**The plan.** A step is planned in small steps when it is taken; until
then it is one line. When a step is done, it shrinks to one line: what
was done, and where. Why a choice was made goes in
`docs/05-decisions.md`, named by its number (#3). A Step's last steps
are its checks and its review.

**The numbering.** Only the item number is a number. Inside an item,
the steps are `i.`, `ii.`, `iii.`, and the small steps inside a step
`a.`, `b.`, `c.`, each level indented 3 spaces
(`global-standards/_CONTENT_HIERARCHY.md`). A place is then named in
full, such as "83 ii. b.". A step that needs a fourth level has become
an item of its own.

**A Done line** is `- N — date — Name`, then what changed, where, how it
was checked, and what was left open and where it went.
