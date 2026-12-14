# TODO

What is being worked on (**Active**), what the user has chosen to come
next (**Priority**), what is decided but not started (**Queue**), what is
not decided (**Ideas**), the last finished items (**Done**), and dual
code (**Parallel paths**). What is true now is in
`docs/04-current-state.md`. How an item moves and how it is written is
at the end.

## Active

One item at a time.

91. **The hall's parts named for what they do, not for the screen**
    - Kind: Step
    - Status: agreed
    - From: 90 (i. a. to c., i. e., iii. a.)

    `backend/project/panes/` follows the browser's three columns
    ("mirrors the three columns on the Projects page"), so the hall
    names a side (The front), and its users reach across siblings: the
    one write path for the tree (`panes/canvas/edit_map.py`, used by
    chat, `saved_trees/`, `seed/` and API) sits in canvas, the reader of
    project history (`panes/create/resolver.py`, used by `timeline.py`,
    chat, `lifecycle.py`, `rename.py`, `accounts/project_account.py`,
    `seed/`) in create,
    and undo is split between `changes/undo.py` (picks the change) and
    `panes/canvas/undo.py` (applies it). The UI's `panes/` keeps its
    names. Done when the hall's folders are named for its parts (the
    tree, its history, the chat turn, project records), each used part
    sits where its users reach it without crossing a sibling, undo is
    one part of `changes/`, `backend/project/` has its readme
    ([[05-decisions]] #96), and [[03-architecture]] § 3 says the new
    layout.

    Folders move with `git mv`; file and function names stay, except
    `screen/`, which names the screen. `timeline.py`, `current_state/`,
    `saved_trees/`, `node/` and `accounts/` stay where they are.
    `changes/undo.py` will import `tree/edit_map.save_map_edit` while
    `tree/` imports `changes/records`: the two folders import each
    other, no module does; the `changes/` readme names it a relation
    across.

    i. `panes/create/` (`lifecycle.py`, `rename.py`, `resolver.py`) to
       `project/record/`, a project's record: made, read, renamed,
       archived. Every import and path mention follows: code, tests,
       `tools/project_check.py`'s import list, `accounts/README.md`.
    ii. `panes/canvas/` (`edit_map.py`, `text_to_tree.py`,
       `add_folder/`, tests) to `project/tree/`, every write to the
       tree; imports follow.
    iii. `panes/chat/` to `project/chat/`, with `screen/chat_thread.py`
       and its test moved up into `chat/`; imports follow.
    iv. `panes/canvas/undo.py` (`undo_map_change()`,
       `redo_map_change()`) into `changes/undo.py` as its second
       section; `api/app.py` follows; `panes/` removed.
    v. Readmes (#96): `project/README.md`, and `record/`, `tree/`,
       `chat/`, `changes/`; their `__init__.py` docstrings shrink to one
       line.
    vi. Docs: [[03-architecture]] § 3 table, § 1 without 91;
       [[04-current-state]] § 2; [[chat]], [[ui]], `node/README.md`,
       `identity/README.md`; paths in 92 and 95. Dated decisions keep
       their paths.
    vii. Checks: `workflow.tools.project_check`, the full pytest run,
       `docs_lint.py`.
    viii. Review (`REVIEW.md`), with the whole-project look (§ 3).

## Priority

What the user has chosen to come next, one line each, in order: the
first is taken next. Only the user puts an item here. The item in Active
is marked `(active)`; when it is done, its line is taken out.

- 91 — The hall's parts named for what they do, not for the screen (active)
- 92 — What the model is sent: the hall's or Model's
- 93 — One clock
- 96 — Shared UI pieces out of the panes
- 99 — The routes split by the hall's parts
- 95 — The folder dialog in the server process
- 98 — The demo's setting kept together, and `app/`'s readme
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

96. **Shared UI pieces out of the panes**
    - Kind: Step
    - Status: raised
    - From: 90 (iii. b., iii. c.)

    `panes/canvas/openPopover.ts` and `confirmPopover.ts` are used by
    `create/accounts/` and `settings/`; `panes/create/projectOrder.ts`
    and `defaultNames.ts` by canvas and `settings/`; and
    `canvas/mapPane.ts` imports from `chat/` (`chatPane.ts`,
    `focusPath.ts`) and `create/` (`renameProject.ts`) to wire the
    panes together. Done when the shared pieces sit in `shell/` or a
    shared folder, with their CSS mirrored ([[ui]]), the wiring is in
    `index.ts`, `app/ui/` has its readme ([[05-decisions]] #96), and
    Parallel paths P7 follows the move.

### Backend and code

92. **What the model is sent: the hall's or Model's**
    - Kind: Question
    - Status: raised
    - From: 90 (ii. b.)

    Hall and Model import each other: `panes/chat/reply.py` uses
    `model/brief/`, and `model/brief/conversation.py` reads
    `project/current_state/` and `project/node/`. What the model is
    sent is built from the project, so either the brief is hall work
    held in a portico, or the portico reaches into the hall. Done when
    it is decided where the brief belongs, and the import runs one way.

93. **One clock**
    - Kind: Step
    - Status: raised
    - From: 90 (ii. c.)

    `storage/paths.py` `now_utc()` is the clock for the hall
    (`panes/chat/reply.py`, `accounts/account_log.py`), while
    `current_state/` calls `datetime.now()` itself, and
    `seed/build.py` `_use_clock()` swaps `now_utc` in every module that
    imported it. Done when one clock, held by the hall or given to it,
    serves all of them and the seed sets it in one place. Touches 76.

95. **The folder dialog in the server process**
    - Kind: Question
    - Status: raised
    - From: 90 (i. d.)

    `panes/canvas/add_folder/choose.py` opens a macOS dialog from the
    server, a setting inside the hall (The front); it works only when
    the server runs on the user's Mac. Done when it is decided where
    the dialog belongs (the setting, `app/server.py`'s side, or the
    browser) and how the hall gets the folder.

99. **The routes split by the hall's parts**
    - Kind: Step
    - Status: raised
    - From: 90 (ii. d., iii. f.)
    - After: 91

    `api/app.py` (592 lines) holds every route, in sections that follow
    the hall's parts, and `ui/src/api.ts` (543 lines, 35 exports) one
    function per route. Each is one job. Done when each section is a
    file of its own, on both sides, named as the hall's parts are after
    91.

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
    (`panes/chat/commands/node_path.py`).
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

98. **The demo's setting kept together, and `app/`'s readme**
    - Kind: Step
    - Status: raised
    - From: 90 (iv. a. to c.)

    The demo's deployment (`Dockerfile`, `fly.toml`, `.dockerignore`)
    sits loose in `app/` beside the parts; [[03-architecture]] § 1
    names `app/server.py` as the setting, but not these. The pages are
    split: `index.html` and `login.html` in `ui/`, four in
    `ui/settings/`, and `login.html` serves the demo only, like
    `src/demo/`. `app/README.md` says only how to run it. Done when the
    demo's setting is kept together and named in § 1, `login.html` sits
    with the demo or the reason it does not is written, and
    `app/README.md` says what belongs in `app/` ([[05-decisions]] #96).

## Ideas (not decided)

Not planned and not built. Moving one into the Queue is a deliberate
choice.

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
  repo's `/full-check`, under `panes/chat/commands/` (was 39).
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
- **First lines that have outgrown their files** — found by 88's
  whole-project look, in no item yet: `model/client.py` says "every
  local-model call" but also picks OpenRouter (P8);
  `ui/src/settings/rows.ts` has a § 2 Formatting (`shortDate()`,
  `madeAndChanged()`, `projectState()`) beside the rows, likely for 80;
  `project/node/tree_as_text.py` holds the lookups `find_path()` and
  `find_node()`, likely for 91; `ui/src/user/activeAccount.ts` also
  keeps the last project opened per account.

## Done

Newest first. The ten newest lines give the context of what was just
done; when a line is added, the oldest leaves, and older lines are found
in git. Items finished before 2026-12-13 left this file without a Done
line; their history is in `docs/05-decisions.md` and git.

- 87 — 2026-12-14 — API reads Model's settings directly. Settled as
  a decision, not moved: `GET /api/model` reads the setting from
  `model/client.py` ([[05-decisions]] #99), named in
  [[03-architecture]] § 1. The comment naming #99 sits in `get_model()`
  in `api/app.py`, not at the import as planned: ruff splits the
  import block around a comment. Parallel paths P8 now names
  `CHAT_PROVIDER`, which the code reads. Checked with
  `workflow.tools.project_check` (no problems) and `docs_lint.py`; 61
  API tests passed. The review found nothing beyond the moved comment.
- 86 — 2026-12-14 — API reaches Storage only through the hall.
  Accounts are a part of the hall, `project/accounts/` with its
  readme: a new `accounts.py` (make, list, read, rename, archive,
  restore, and `delete_account()`, which refuses while the account
  holds projects and erases its log), and `account_log.py`,
  `project_account.py` and its test moved there from `panes/create/`.
  `api/app.py` § 7 calls it; `answers_to_browser.py` reads
  `record["project_id"]`. `api/demo/check.py` keeps calling
  `storage/sandboxes.py`, as the setting ([[05-decisions]] #98).
  Beyond the plan: the seed also reads through the hall
  (`get_latest_for_project()` and the rest of `resolver.py`), so it
  calls Storage only for its folder and clock; `resolver.py` had the
  functions already. [[03-architecture]] § 1 and § 3,
  [[04-current-state]], and 91's and 93's text follow. Checked with
  `workflow.tools.project_check` (no problems), 185 tests passed; the
  review found a stale "Judgment" line in `project_account.py`
  (removed), and the whole-project look nothing new.
- 88 — 2026-12-14 — The replay check out of the hall. The check
  (`mismatch()`, `main()`) moved from `project/changes/replay.py` to
  the tool `backend/seed/replay_check.py` and reads through Storage;
  Storage points at any data folder with `use_folder()` in
  `storage/sandboxes.py`, which `seed/build.py` now uses in place of
  swapping `sandboxes.ROOT`. The seed's direct Storage calls are named
  as a tool's (its docstring, `backend/seed/README.md`,
  [[03-architecture]] § 1). `project_check.py`,
  [[04-current-state]] and `changes/__init__.py` follow. Checked with
  `workflow.tools.project_check` (no problems), 185 tests passed, and
  by hand: the check fails on a copy with one node renamed. The
  whole-project look gave `seed/__init__.py` its new first line and
  took the old `current/` targets out of `tools/docs_lint.py`; the
  other outgrown first lines it found are in 80, 86, 91, 93 and 95.
  The account calls go through the hall with 86.
- 89 — 2026-12-14 — `foundation/`: taken out or put to use. Answered:
  moved to the branch `parked/foundation` (at 486c897) and removed
  from the code ([[05-decisions]] #97). Its 14 files out of
  `app/backend/`, its `exclude` entry out of `app/pyproject.toml`, its
  lines out of `docs/03-architecture.md` § 1 and
  `docs/04-current-state.md`, and Parallel paths P1 and P2 out. § 1's
  list of open items also brought up to date after 94 and 97.
  Checked with `workflow.tools.project_check` (no problems), 185 tests
  passed (33 fewer, `foundation/`'s own), `docs_lint` clean; the
  review found nothing more. The branch is local only.
- 94 — 2026-12-14 — Stale text in the backend. `project/__init__.py`
  says [[03-architecture]] § 1's center; the pipeline Nodes paragraph
  out of `project/node/README.md`; the references to `TODO.md` 54 in
  `project/changes/` and `identity/README.md` point to #80, #83, #84
  and #85, and the one to 62 is dropped, as the line already names
  #87; `records.py` no longer calls a change id `change_…`;
  `model/__init__.py` and `storage/__init__.py` name their portico
  instead of "Faculty", and Storage lists all seven files;
  `app/server.py` prints `Running at http://…/`. Text only. Checked
  with `workflow.tools.project_check` (no problems), 218 tests passed,
  `docs_lint` clean; the review found nothing. The `panes/` line in
  `project/__init__.py` is left for 91.
- 97 — 2026-12-14 — Dead node status and the map's CSS in the chat's
  file. The map's `status` field taken out end to end:
  `api/answers_to_browser.py` (`map_tree()`, `_node()`), `MapNode` in
  `src/dataShapes.ts`, `src/panes/canvas/nodeFamily.ts` and
  `drawNodes.ts`; it comes back with whatever `resolved` is given to
  drive. `.node-done`, `.node-current` and `.node-open` deleted from
  `css/panes/chat/conversation.css`, `.plan-busy` moved to
  `css/panes/canvas/map.css`. `.node-open` had overridden
  `.progress-depth-row`'s muted colour, so `.progress-node-rename` now
  sets the text colour itself and the map looks as before. Checked with
  `workflow.tools.project_check` (no problems), 218 tests passed, `tsc`
  passed; the review found nothing. The whole-project look was not
  repeated: the step only removed code and moved one rule.
- 90 — 2026-12-14 — A plan to bring the codebase into Stellata's
  form. `backend/project/`, the rest of `app/backend/`, `app/ui/src/`
  with its `css/`, and the rest of `app/` gone through a level deeper
  with the method's three questions and `FORM.md` § 3; the findings
  (written out in commit 9b5160e) became Queue 91 to 99,
  86 and 88 widened, 66 taken into 89, and the order put in Priority.
  A readme in each folder that holds more than one part, written with
  the Step that tidies it ([[05-decisions]] #96, reopening #95);
  `docs/03-architecture.md` § 1 names the items. Checked with
  `workflow.tools.project_check` (no problems), 218 tests passed; the
  whole-project look stands from 84, no code changed since but one
  docstring. No code moved.
- 66 — 2026-12-14 — Parked Time code. Not done: taken into 89, which
  asks the same of `backend/foundation/`.
- 84 — 2026-12-14 — Stellata, answered for this project.
  `STELLATA.md`, `STELLATA_DEFINITIONS.md` and `FORM.md` in
  `global-standards/`, unchanged, loaded by `CLAUDE.md`, with two rows
  in `COLLABORATION.md` § Docs; `docs/03-architecture.md` § 1 Form
  names the hall (`backend/project/`), the porticos (API, Storage,
  Model), no front, and each part's level relative to `app/backend/`;
  later sections numbered one higher, references updated. No new
  readmes ([[05-decisions]] #95, reopening #93). Checked with
  `workflow.tools.project_check` (no problems), 218 tests passed, the
  copies with `diff`; the whole-project review found no file grown past
  its first line. The misfits found are 86 to 89.
- 85 — 2026-12-13 — The workflow in `workflow/`, as in solidopals.
  Everything about the way of working moved into `workflow/`; the
  brief renamed `docs/00-brief.md`; tools, hook, references and
  `CLAUDE.md` follow ([[05-decisions]] #94, reopening #93). Checked with
  `workflow.tools.project_check` (exit 0), 218 tests passed, `tsc`
  clean, the hook live from its new path.

## Parallel paths

Dual code is allowed; **unnamed** dual code is not. Update this table
when a path is deleted, rewired, or reclassified.

| # | Pair | Status | Where |
|---|---|---|---|
| P4 | Tree as text: indented labels vs ASCII tree | Deliberate, one per side | `project/node/tree_as_text.py` (`tree_lines()`, for the model) vs `ui/src/panes/canvas/copyAsText.ts` (clipboard); same walk, the model side cannot run in the browser and the clipboard should not need a server round trip |
| P5 | Event kind → word: Logs titles vs day tally | Deliberate, different grain | `project/timeline.py` `GROUPS` ("Map") vs `project/current_state/build_current_state.py` `_TALLY_WORDS` ("added", "removed", "imported"); a new event type goes in both, or it shows as Other / other |
| P7 | Popover dismiss (close on outside click / Esc) | Shared helper exists, three copies left | `panes/canvas/openPopover.ts` `openPopover()` is used by the confirmation (`confirmPopover.ts`) and Send to (`settings/sendTo.ts`). The node ⋯ menu (`panes/canvas/drawNodes.ts`), the saved-tree picker (`savedTrees/insertTree.ts`), + Add (`addMenu.ts`) and the chat / menu (`panes/chat/commands/menu.ts`) still close themselves with their own code; each differs a little (scroll inside the picker, the menu's toggle) |
| P8 | Chat model call: local Ollama vs hosted OpenRouter | Deliberate, one per environment | `backend/model/client.py` `send_chat()` picks one by `CHAT_PROVIDER`: `ollama.chat()` (default) or `openrouter.chat()` (public demo, [[05-decisions]] #70). Same model, temperature, and no-reasoning setting on both; a change to one (e.g. a new option) must be made in both |
| P9 | Default theme: page script vs `theme.ts` | Deliberate, the script prevents a light flash | Every page in `app/ui/` (`index.html`, `login.html`, `settings/*.html`) sets `data-theme` in a small inline script before the CSS loads; `src/user/theme.ts` `getTheme()` decides the same default for the code. Dark unless the user chose light: a change to the default goes in both |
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
