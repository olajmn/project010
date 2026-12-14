# TODO

What is being worked on (**Active**), what the user has chosen to come
next (**Priority**), what is decided but not started (**Queue**), what is
not decided (**Ideas**), the last finished items (**Done**), and dual
code (**Parallel paths**). What is true now is in
`docs/04-current-state.md`. How an item moves and how it is written is
at the end.

## Active

One item at a time.

107. **The whole codebase at file level**
    - Kind: Step
    - Status: agreed
    - From: the conversation of 2026-12-14

    Every source file in `app/backend/` and `app/ui/src/`, tests left
    out, is read in full and asked the questions in
    `global-standards/AI_COLLABORATION_GUIDE.md` §10 and `REVIEW.md`
    § 3: whether its first line says its one job, its Contents block
    matches its sections, its comments match the code, anything is
    unused or done twice, it is in the right folder, and it follows
    `CONVENTIONS.md` and `global-standards/CODE_STYLE_GUIDE.md`. Done
    when every file has been through, and every finding is fixed or is
    an item of its own. `ui/css/` is not part of it.

    i. The survey, without code changes: folder by folder, the
       findings in one list per side, the backend first, then the UI.
    ii. The findings fixed in small steps, by theme, the bugs first;
       each agreed before it starts, and its open question asked then.
       B18, B21, B22, B31, B35, B36, B40, U1, U2, U3, U5, U7, U17, U28,
       U36, U37, U38, U39's event name, B17's words, and U33's names
       went to 108-112.
       a. Done: `activeAccount()` and `syncActiveAccount()` in
          `user/activeAccount.ts` decide the active account; the newest
          live one, the last the server lists, takes a lost one's place.
          `syncActiveUser()` is gone, and the panel's "Pick an account
          above.", which can no longer show, with it. Type check passes.
       b. Done: `mapPane.ts` keeps the frame's handle and calls
          `destroy()` at the start of each `render()`; after it, a
          pending `paint()` does nothing. The handle's unused `refresh`
          is gone, and `frameControls.ts` no longer keeps `view` and
          `viewPinned` (U31, U32). Type check passes.
       c. Done: deleting a saved tree is a bug fixed (B20).
          `remove_saved_tree(latest, tree_id)` checks the project's
          account as `insert_saved_tree()` does, through `_own_tree()`;
          the route is `POST
          /api/projects/{project_id}/saved-trees/{tree_id}/delete`, and
          `deleteSavedTree()` takes the project id. Tests cover another
          account's tree. pytest, type check and `project_check` pass.
       d. Done: the create form says to make an account in Settings →
          Directory; `accountOrAsk()` and `clearError()` in
          `createForm.ts` hold the no-account check and the clearing of
          the error once; `projectFromFolder.ts`'s "root beads" and its
          wrong empty-name comment are fixed (U15, U16). Type check
          passes.
       e. Done: node names in Current state are taken out on both
          sides, since no summary row names a node (B24, U18): `_row()`
          gives `{label, text}`, and `withNodeButtons()`, `onNode`, the
          `.current-state-node` rules and the line in
          `docs/02-product.md` are gone. `_summary()` counts the map with
          `count_nodes()` and `_map_depth()`, and `_without_chat()`
          leaves chat lines out in one place (B25). pytest, type check
          and `project_check` pass.
       f. Done: backend comments and docstrings match the code (B1, B2,
          B8, B9, B11, B12, B13, B26, B38, and B15's line on
          `timeline.py`). "About frame" is kept, since the thread still
          draws one (`showOnlyThis.ts`); "About-focus" now says it.
          Comments only; pytest, Ruff, mypy and `project_check` pass.
       g. Done: backend first lines and Contents blocks say what each
          file holds (B4, B5, B15, B17's first lines, B19, B23, B30,
          B33, B34). `PROJECTS_DIR` is in `project_persistence.py`'s
          section 2; `resolver.py`, small, has no section comments;
          `build_current_state.py`'s private helpers are in its section
          3, Helpers, and `_TALLY_WORDS` in Settings; the `__init__.py`
          files no longer list their files. No behaviour changed;
          pytest, Ruff, mypy and `project_check` pass.
       h. Done: Storage written once (B3, B6, B7, B15's aliases, B16).
          `storage/json_file.py` reads and writes the whole JSON files;
          the three persistence files build their paths from
          `paths.data_dir()`, so `PROJECTS_DIR`, `ACCOUNTS_FILE`,
          `SAVED_TREES_FILE` and `ensure_data_dir()` are gone and the
          tests replace only `paths.DATA_DIR`. `load_project_history()`
          is gone; `timeline.py` reads the current record through
          `resolver.py`. Accounts and saved trees now end in a newline.
          pytest, Ruff, mypy and `project_check` pass.
       i. Done: other backend code done twice (B10, B14, B27, B28, B29,
          B32, B37, B39). `node/tree_as_text.py` holds `path_label()`
          and `id_at_path()`, moved from `chat/commands/node_path.py`,
          which the chat, `/id` and the seed build use; `find_node()`
          reads `find_path()`, and `tree_of()` is gone.
          `_siblings_under()` in `edit_map.py` finds a parent's child
          list once. The rename note reads the change record;
          `thread_for()`, `OutlinePreview`, `RenameAccount`, the demo
          package's `guard` and the seed's `Clock.at()` are gone, and
          `storage/clock.as_text()` formats a time once. pytest, Ruff,
          mypy and `project_check` pass.
       j. Done: UI code that is unused, and UI comments that no longer
          match (U4, U6, U8, U9, U22's `threadEl`, U23, U26, U27, U29,
          U32's `frameInner()` and `keepAnchor()`, U33's `index.ts`
          line, U40). The old browser key and `shared/defaultNames.ts`
          are gone, and with them P11 and `lifecycle.py`'s
          "New project #N"; the paste preview answers `{kept}` only;
          `applyStoredTheme()`, `projectsNewestFirst()` and the map's
          unused fields, row attributes and parameters are gone;
          `projectChromeId()` is `projectShortId()`; the camera gives
          `frameSize()`, and `hiddenSelection.nearestVisibleRow()`
          climbs to a visible row once. U11's comment needed no change:
          the thread still draws "About …" (f). pytest, type check,
          build and `project_check` pass.
       k. Done: the pointer drag and the edit-in-place, each written
          once (U10, U20, U30). `shell/pointerDrag.ts` holds the
          capture, the one pointer and every way a drag ends, for the
          two columns and the Current state panel, which now also ends
          its drag on blur and takes only the left button.
          `shared/editInPlace.ts` holds the field, Enter, Escape and
          blur, for a node's name and the project's title. U30's undo
          errors went to m. Type check, build and `project_check`
          pass.
       l. Done: the small box beside a control, written once (U21,
          U25). `shared/openPopover.ts` takes an optional `toggle`,
          whose clicks are left to it, and a wheel inside the box no
          longer closes it. + Add, the ⋯ menu (now built on open), the
          saved-tree picker, the `/` menu and the account switcher open
          their box with it; `closedByThisClick` and the other
          document listeners are gone, and + Add now also closes on a
          wheel outside it. The `/` menu is a `.progress-menu` on
          `<body>`, placed like the others; its rules in
          `css/panes/chat/agent-chat.css` lost `.project-chat` and
          their position and box rules, and `panes/chat/README.md` names
          the popover box among what the chat needs. Type check, build
          and `project_check` pass.
       m. Done: the error line, the busy state and the time format,
          each written once (U24, U34, U22, U39's `timeOf()`, U30's
          undo errors). `shared/errorLine.ts` (`errorLine()`,
          `showErrorLine()`) is used by the map, the create form, the
          chat's send and the Settings pages, `pasteForm.ts` too;
          `settingsError()` is gone, and an undo that fails shows an
          error line under the map, as a node's rename now does with
          "(error: …)". `settings/busyAction.ts` (`runBusy()`, `Page`)
          serves Archive's actions, Send… and Directory's Delete and
          Save. `shared/dateText.ts` (`dateText()`, `clockTime()`)
          holds the month names once, for the chat's times (built once
          in `messageRow.ts`, now a fixed 24-hour clock), the log,
          Settings dates and `focusPath.ts`. Left: `index.ts`'s
          "(error: …)" in the empty main, which is not an error line,
          and Directory's Create, which U34 does not name. Type check,
          build and `project_check` pass.
       n. Done: the selection fields in `index.ts` set and cleared in
          one place (U11). `openProject()`, `selectNode()` and
          `selectDay()` are the only writers of the four fields, whose
          type moved from `panes/create/projectsForAccount.ts`, where
          `ensureSelectionInActiveUser()` became `projectToOpen()`,
          which returns the project to open. A new project, or an
          answer for another project than the open one, now opens with
          nothing picked. `load()` finds the wanted project once.
          `app/ui/README.md` names `errorLine.ts` and `dateText.ts`,
          missed in m. Type check, build and `project_check` pass.
       o. Done: chat turns by label only (U19), the fallback taken out
          on both sides. `showOnlyThis.ts` frames a node by id only;
          `resolveNodeId` is gone from it, `chatPane.ts` and
          `mapPane.ts`, with `nodeIdForLabel()` and the frame's
          `focusLabel`. `conversation.py`'s `_part_name()` names no
          part without an id, and `past_turns()` always takes `nodes`;
          `chat_thread.py` gives `focus` only with the id. The tests'
          turn about Beds has its id, as every turn in `data/` and
          `demo_seed/` has. Pytest, type check, build and
          `project_check` pass.
       p. `shell/collapseToRail.ts` written as what it is, the chat's
          column (U12). Plan agreed, not started:
          1. `shell/collapseToRail.ts` becomes `shell/chatColumn.ts`
             (`installChatColumn()`, `ChatColumnOpts`,
             `ChatColumnApi`); `railWidth` goes, the closed width
             being 0; the comments name the chat, not "chat panel,
             sidebar, …" or a rail. Its numbers still come from `CHAT`
             in `columnWidths.ts`.
          2. `css/shell/columnRail.css` becomes `css/shell/chatColumn.css`,
             mirroring `src/`; `css/style.css`'s import and the
             comments in it and `css/panes/chat/chatToggle.css`.
          3. `shell/columnWidths.ts`: the import, `CHAT.railWidthPx`
             gone, "nearer rail than snap" reworded. `index.ts`:
             `chatRailApi` becomes `chatColumn`.
          4. The old name in `shell/README.md`, `app/ui/README.md`,
             `docs/04-current-state.md` § 2 and Queue 105; the
             findings and Done keep it.
          5. Grep for the old names, type check, build,
             `project_check`, the review. Nothing on the page changes.
    iii. Checks and the review (`REVIEW.md`), with the whole-project
       look.

    Findings, backend (paths from `app/backend/`):

    - `identity/`: none.
    - `storage/`:
      - B1. `focus_step_id` in comments where the key is
        `focus_node_id`: `storage/project_persistence.py:175-176`,
        `project/tree/edit_map.py:242`, `project/chat/chat_thread.py:28`
        and `:38`, `project/chat/conversation.py:50`.
      - B2. `storage/saved_trees_persistence.py:81` says `source` is
        `{project_id, step_id}`; the code writes `node_id`.
      - B3. `load_project_history()` in `project_persistence.py` is an
        alias of `load_project_events()`, used only by
        `project/record/resolver.py`, and not in § Parallel paths.
      - B4. `project_persistence.py`'s Contents does not match its
        sections: `PROJECTS_DIR` is listed under 1, "Identity", which
        holds only `record_project_id()`; section 2's heading differs
        from its Contents line.
      - B5. `project_persistence.py`'s first lines use "SoT" and "slim
        change tape" instead of saying its job in plain words.
      - B6. The atomic JSON write is written three times
        (`accounts_persistence.py`, `saved_trees_persistence.py`,
        `project_persistence.py`), the corrupt-JSON error twice.
      - B7. `paths.data_dir()` chooses the sandbox or `data/`, but
        `accounts_persistence.py`, `saved_trees_persistence.py` and
        `project_persistence.py` choose again around their own
        constants, which the tests replace (`api/conftest.py` and
        others).
      - B8. `paths.py`'s docstring names only projects and accounts
        under `DATA_DIR`, not the account logs and saved trees.
      - B9. No docstring: `sandboxes.remove()`,
        `saved_trees_persistence.get_saved_tree()`,
        `project_persistence.current_path()` and `events_path()`.
    - `project/node/`:
      - B10. `tree_as_text.py`: `find_node()` repeats `find_path()`'s
        walk; `tree_of()` is used only by `path_lines()`, which strips
        and re-indents its lines instead of walking at the right depth.
    - `project/tree/`:
      - B11. `edit_map.py`: `move_map_node()` and `rename_map_node()`
        name their parameter `step_id` in the docstring; it is
        `node_id`.
      - B12. `edit_map.py`, `import_map_outline()`'s docstring names
        `parse_outline.py`, "server.py's preview route",
        `outlinePreviewWithToggleableRoot()` and `projects.ts`; they
        are now `text_to_tree.py`, `post_outline_preview()` in
        `api/routes/tree.py` and `applyExclusions()` in
        `ui/src/panes/canvas/pasteForm.ts`. `_validate_forest()` names
        a `build()` that does not exist.
      - B13. `text_to_tree.py`, `parse_outline()`'s docstring names
        `progression_zoom.import_map_outline()` and "server.py's
        preview route".
      - B14. `edit_map.py`: `add_map_node()` and `import_map_outline()`
        find the parent and its child list with the same eleven lines.
    - `project/changes/`: none.
    - `project/record/`:
      - B15. `resolver.py`: its three readers only rename Storage's
        (`get_history_for_project()` calls `load_project_history()`,
        itself an alias, B3); its first lines use "SoT", "event tape"
        and "board-building logic"; its section comments are not the
        numbered kind with a Contents block; `created_at_key()` says
        `timeline.py` sorts by it, which it does not.
      - B16. `timeline.py` reads `load_current()` from Storage, past
        `resolver.py`, which `record/README.md` says is the reading.
      - B17. `lifecycle.py`'s first lines: "no engine", "Cancelling
        never does", and "Identity and current state stay in
        resolver.py" do not say what the file does; its words mix
        cancel and archive (key `cancelled`, event `archived`).
        `cancel_project()` and `restore_project()` are the same
        function with two values swapped.
    - `project/accounts/`:
      - B18. `project_account.py`: `set_project_user()` sends a project
        to an account, but its name says user; one act has three words
        (feedback "Moved to account", event `owner_changed`, account
        log `project_sent`); its docstring compares it with the chat's
        `reply()`, which is not its subject.
      - B19. `accounts/__init__.py`, `saved_trees/__init__.py` and
        `current_state/__init__.py` list their files, which
        `accounts/README.md` and `project/README.md` already do.
    - `project/saved_trees/`:
      - B20. `saved_trees.py`: `save_tree_from_node()`'s docstring says
        `step_id`; `remove_saved_tree()` has no docstring, and deletes
        a tree of any account by its id (`POST
        /api/saved-trees/{tree_id}/delete`), while
        `insert_saved_tree()` checks the account. Open question: is
        that meant?
    - `project/timeline.py`:
      - B21. `GROUPS` keeps `suggested` and `chat_added_nodes`, which no
        code writes and no log in `data/` or `demo_seed/` holds;
        `build_current_state.py`'s `_TALLY_WORDS` and `_CHAT_EVENTS`
        keep them too.
      - B22. The event names are listed in four tables:
        `timeline.GROUPS`, `build_current_state._TALLY_WORDS`,
        `changes/describe._VERB` and `changes/replay.MAP_EDITS`. A new
        event has to be added to each.
    - `project/current_state/`:
      - B23. `build_current_state.py`: its first lines use "SoT",
        "tape" and "pulse"; the Contents leaves out `_TALLY_WORDS`,
        `_work_events()`, `_tally()`, `_change_lines()` and the time
        helpers, and section 2 holds private helpers of section 3's
        kind.
      - B24. `_row()`'s `nodes` is never passed, so every summary row
        has `nodes: []`, while `ui/src/dataShapes.ts:47` and
        `drawCurrentState.ts:38` draw them as clickable labels.
      - B25. `_map_size()` counts nodes as `node.count_nodes()` does,
        and the chat lines are left out twice (`build_current_state()`
        and `_work_events()`).
    - `project/chat/`:
      - B26. `focus_step_id` also in `commands/add.py:5` (B1); "About
        frames" and "About-focus", names of a screen that is gone, in
        `storage/project_persistence.py:176`, `reply.py:55` and
        `commands/select.py:3`.
      - B27. `chat_thread.py`: `_rename_note()` reads a node rename back
        from its feedback sentence ("Renamed node: old → new"), while
        the same log line holds the rename's change record with `from`
        and `to`.
      - B28. `chat_thread.py`: `thread_for()` only loads the history
        when it is not given; its one caller,
        `api/answers_to_browser.py:54`, always gives it.
      - B29. A node's path as "A / B" text is built in three places:
        `chat_thread.thread_messages()`, `conversation._part_name()`
        and `commands/node_id.py`.
      - B30. `reply.py`'s first line, "You send a message, you get a
        reply back.", does not name the file's job: one chat turn, a
        command or a model reply, saved.
    - `model/`:
      - B31. `budget.py` reports an over-long prompt with
        `print("(debug: …)")`, the one signal that the prompt does not
        fit (`build_current_state.changes_text()` points to it).
    - `seed/`:
      - B32. `build.py`: `_node_id()` walks a label path as
        `chat/commands/node_path.id_at_path()` does, with "/" instead
        of " / "; `Clock.at()` formats a time as `clock.now_utc()`
        does.
      - B33. `seed/__init__.py` repeats `seed/README.md` (as B19).
    - `api/`:
      - B34. `answers_to_browser.py`'s first lines name "a simulated
        user"; it shapes accounts.
      - B35. Errors reach the terminal as `print("(debug: …)")` in
        `answers_to_browser.project_view()`, `routes/chat.py`,
        `demo/check.py` and `model/budget.py` (B31); the backend has no
        logging.
      - B36. The act of sending a project is called user, owner and
        account (B18): route `/api/projects/{id}/user`, body
        `ProjectOwner`, `post_project_owner()`, error "no such project
        or user". Archiving is `/cancel` and `post_cancel_project()`
        (B17).
      - B37. `request_bodies.py`: `TextBody`, `OutlinePreview` and
        `RenameAccount` are the same model, `{text}`.
      - B38. `folder/rules.py`'s first lines: "Not a prompt, and not
        Read map", a feature removed long ago; `folder/walk.py` calls
        the forest "a tree of entities".
      - B39. `demo/__init__.py` exports `guard`, which nothing imports
        from there.
      - B40. `demo/check.py`'s `guard()` answers through a
        `BaseHTTPRequestHandler`-shaped object, which
        `demo/middleware.py`'s `_GuardRequest` builds from a FastAPI
        request and turns back into a response: the shape of the
        server before FastAPI, kept as a second way to answer a
        request, and not in § Parallel paths.

    Findings, UI (paths from `app/ui/src/`):

    - Root files, `api/`, `demo/`, `shared/`, `user/`:
      - U1. `api/`: each of its 25 calls repeats the fetch, the check,
        and the JSON read, and a failed answer becomes an error in
        three ways: `request failed: <status>`, dropping the server's
        reason (`fetchAccounts()`, `archiveAccount()`,
        `fetchProjects()`, `archiveProject()`,
        `fetchArchivedProjects()`, `fetchSession()`, `fetchModel()`);
        `httpErrorMessage()`; or its own `slice(0, 200)` (`changes.ts`,
        most of `tree.ts`, `chooseFolder()`).
      - U2. `api/request.ts`: `httpErrorMessage()` digs the reason out
        of an HTML error page ("Error code: … <p>"), the old server's;
        every error is now plain text (`backend/api/app.py`, B40).
      - U3. Old words for accounts: `dataShapes.ts`'s Contents says
        "Simulated users" and its heading "Accounts (simulated
        seats)"; `user/activeAccount.ts` says "simulated account" and
        names `getActiveUserId()`, `setActiveUserId()` and
        `userLabel()`; `shared/projectOrder.ts` has
        `projectsChronologicalForUser(…, userId)`; `api/accounts.ts`
        has `setProjectUser()` (B18).
      - U4. Readers of old data with nothing left to read:
        `user/activeAccount.ts`'s `LEGACY_STORAGE_KEY`
        (`activeSimUserId`, `workflow/docs/05-decisions.md`, the
        `account_id` decision, whose backend half,
        `legacy_migration`, is gone); `shared/defaultNames.ts` turns
        "New project #4" into "New project 4", a name no data in
        `data/` or `demo_seed/` has, as
        `backend/project/record/lifecycle.py`'s `_DEFAULT_NAME_RE`
        still counts it.
      - U5. `userLabel()` treats the name "user" as no name, the
        default `backend/storage/accounts_persistence.rename_account()`
        writes for an empty one: one rule kept in two places by a
        magic word.
      - U6. `shared/projectOrder.ts` uses "map chrome" and "bead", old
        names for the map's top row; `projectsNewestFirst()` only
        reverses a list.
      - U7. `shared/confirmPopover.ts` builds its box from
        `progress-menu` classes, named for a menu that is gone, and
        marks every action button `data-action="remove"`, whatever it
        does.
      - U8. `user/theme.ts`: `applyStoredTheme()` is `applyTheme()`
        with its default.
      - U9. `dataShapes.ts`: section 5 is "Model boundary" and
        `ModelView` a "peek at model.client dials"; the page calls it
        the model.
    - `index.ts`, `shell/`:
      - U10. `shell/columnWidths.ts`'s `installColumnResize()` and
        `shell/collapseToRail.ts`'s `installCollapseRail()` each hold
        the same drag handling: the pointer capture, `endDrag()`, and
        the five end-of-drag listeners.
      - U11. `index.ts`: the four selection fields are cleared by hand
        in `onSelectProject` and `onCloseProject`, and set in pairs in
        three more places; `markChosenFrame()` names "the chat's About
        frame" (B26); `load()` finds the wanted project twice.
      - U12. `shell/collapseToRail.ts` is written for any column
        ("chat panel, sidebar, …", a "rail"), but only the chat uses
        it, and its rail is 0 wide.
    - `panes/create/`:
      - U13. `projectsForAccount.ts`: `syncActiveUser()` picks the
        account with the largest id (`a.id > b.id`), the newest while
        ids were counters; ids are random now
        (`backend/identity/README.md`: nothing compares ids by size),
        so it picks an arbitrary account.
      - U14. Whether the active account is still live is decided in
        three places with two answers: `syncActiveUser()` picks
        another, `accounts/panel.ts`'s `rebuild()` clears it, and
        `accounts/brandButton.ts` checks it again.
      - U15. `createForm.ts` tells a visitor with no account to "pick
        or create an id — click the label at the top of the sidebar"
        and "Pick or create an id above"; accounts are made in
        Settings → Directory, and the label says "Choose an account".
        The no-account check and its message are written twice
        (`mint()`, `addFolder()`), and the error is cleared the same
        way twice.
      - U16. `projectFromFolder.ts`: "root beads", an old word; the
        comment "Empty falls through to the server's `New project N`"
        is wrong, since an empty name takes the folder's name.
      - U17. `renameProject.ts` (`progress-name-input`) and
        `accounts/accountSwitcher.ts` (`progress-menu`) use the old
        class names of U7; `renameProject.ts` sets the browser's
        `title`, where the other symbol-less controls use
        `shell/tip.ts`.
    - `panes/chat/`:
      - U18. Clickable node names in Current state:
        `currentState/drawCurrentState.ts`'s `withNodeButtons()`, the
        `onNode` callback, and `chatPane.ts`'s `resolveNodeId` for it
        only run for a summary row's `nodes`, which the server always
        sends empty (B24).
      - U19. Chat turns about a node by label only, without
        `focus_node_id`: `showOnlyThis.ts`'s label frames and
        `resolveNodeId` ("when history omitted focus_node_id"), and
        `backend/project/chat/conversation._part_name()` "without an
        id". No chat turn in `data/` or `demo_seed/` lacks the id.
      - U20. The pointer drag is written a third time in
        `currentState/resizePanel.ts` (U10).
      - U21. `commands/menu.ts` opens and closes its own panel with
        document listeners, beside `shared/openPopover.ts`, which the
        other boxes use.
      - U22. `messageRow.ts` builds a message's time twice
        (`messageRow()`, `noteRow()`); it and `showOnlyThis.ts` say
        "the Projects chat" and "About-frame", old names (B26);
        `chatPane.ts` exports `threadEl`, which nothing reads.
    - `panes/canvas/` (but `zoomAndPan/`):
      - U23. `mapPane.ts`: `removeBead()` says "there is no undo yet
        (TODO 54)"; undo exists (`undo.ts`). `installMapPane()` returns
        `clearNodeSelection` and `nodeIdForLabel`, and the file exports
        `nodeIdForLabel()` and `countUnder()`; nothing outside the file
        uses them. The "Looking at:" note and the paste and folder
        hints are refreshed by the same lines twice.
      - U24. An error line, `<p class="error">(error: …)</p>`, is built
        by hand in nine places: `mapPane.ts` (three), `nodeMenu.ts`,
        `renameNode.ts`, `bottomBar.ts`, `folderForm.ts`,
        `panes/create/createForm.ts` and `panes/chat/sendMessage.ts`.
      - U25. A small box opened next to a control and closed on an
        outside click or Escape is written four times:
        `shared/openPopover.ts`, `addMenu.ts`, `drawNodes.ts`'s node
        menu, and `savedTrees/insertTree.ts`'s picker (and a fifth,
        `panes/chat/commands/menu.ts`, U21).
      - U26. `drawNodes.ts`: `childGuide()` ignores its argument and
        returns four spaces, kept only to compute a depth that
        `nodeFamily.ts` already gives, so the fallback branches without
        a family node never run; `indentWidth()` only calls
        `indentRem()`; `onRemoveNode` is passed through three functions
        to `fillBeadUnit()`, which ignores it; `form.dataset.addForm`
        is set and never read.
      - U27. `nodeFamily.ts`: `isParent` repeats `hasChildren`, and the
        `data-is-parent` and `data-is-child` it stamps are read
        nowhere; its first lines name `mapLines`, which is
        `lines/addLines.ts`. `idView.ts` names `nodeId.ts`, which is
        `ids.ts`. `copyAsText()`'s `airBetweenSiblings` option is
        never passed.
      - U28. Old names for the map in code: "bead", "progress",
        "plan", "pole", "waypoints", "grain", "spine" (`addBead()`,
        `removeBead()`, `beadLabel()`, `PlanClickHandler`,
        `.progress-row`, `.progress-bead-btn`, `plan-busy`,
        `is-grain-hidden`); the node menu's action ids `register` (Add
        here) and `analyze` (Talk about this), and the detail "no AI,
        just record it"; the Line view is `skeleton` in
        `lineView/textOrLine.ts` but `line` in `lines/drawLines.ts`.
      - U29. `pasteForm.ts`: the preview's `stripped` answer is never
        read (only `kept`), though `backend/api/routes/tree.py` parses
        the text both ways for it; its first line says "the Projects
        map".
      - U30. `renameNode.ts` and `panes/create/renameProject.ts` hold
        the same edit-in-place (field, Enter, Escape, blur), as the
        first says; undo errors go only to `console.error`
        (`undo.ts`).
    - `panes/canvas/zoomAndPan/`:
      - U31. `mapPane.ts` drops the handle `installMapScale()` returns,
        so `refresh()` and `destroy()` are never called: each redraw of
        the map leaves the old frame's `ResizeObserver`
        (`frameControls.ts`) and the camera's listeners
        (`panAndZoom.ts`) on a frame no longer on the page.
      - U32. `frameControls.ts`: `view` and `viewPinned` are written in
        four places after the start and read in none (the map's
        classes hold the view); `frameInner()` is written again from
        `panAndZoom.ts`; `keepAnchor()` climbs to the nearest visible
        ancestor as `hiddenSelection.ts` does.
      - U33. The depth buttons are `zoomOutBtn` and `zoomInBtn`, and
        depth is "grain" throughout (`data-map-grain`, `bumpGrain()`),
        while the page says "Show less depth" and the camera has a
        real zoom; `index.ts`'s one line, "living viewport: chrome
        (grain + Text|Line) + camera", does not say what the folder
        does.
    - `settings/`:
      - U34. "Busy, work, repaint, or show the error" is written four
        times: `busy()` in `archive.ts`, `sendAction()`, and
        Delete and Save in `directory.ts`; `showError()` is written
        in `archive.ts` and `directory.ts`, each repeating
        `settingsError()`'s "(error: …)" text.
      - U35. Deleting the active account in `directory.ts` picks the
        next one by the largest id, the same choice as U13.
      - U36. `createAccount(name || "user")` and `editableName()`
        lean on the "user" label (U5).
      - U37. An account's "Delete" calls `archiveAccount()`, and a
        project's state reads `cancelled` and shows "Archived"
        (B17, B36); Send… calls `setProjectUser()` (B18, U3) and
        its box uses the `progress-menu` classes (U7).
      - U38. `ProjectView.created_at` is the project's last change,
        and Settings reads it as "changed" throughout; the name says
        the opposite of `started_at`'s "made".
      - U39. `withAccountNames()` in `details.ts` tests the event
        name `project_sent`, a fifth place that knows the event
        names (B22); `logList.ts`'s `timeOf()` is the chat's time
        format again (U22).
      - U40. Small: `general/page.ts` says "About-style model facts";
        `mountDirectory()` tests `active.length > 0` and then
        `=== 0` where one `else` would do.

## Priority

What the user has chosen to come next, one line each, in order: the
first is taken next. Only the user puts an item here. The item in Active
is marked `(active)`; when it is done, its line is taken out.

- 107 — The whole codebase at file level (active)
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
    `shell/collapseToRail.ts`, `panes/chat/currentState/`,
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
113. **`_CODE_STRUCTURE.md` taken in**
    - Kind: Step
    - Status: agreed
    - From: the conversation of 2026-12-14
    - After: 107
    - Open: whether the check is a script of its own, as solidopals'
      `check_code_structure.py`, or a sub-check of `project_check.py`.

    `global-standards/_CODE_STRUCTURE.md` is the one standard from the
    `wf-workflow` template not in this project; [[05-decisions]] #93
    left it out, since it means a Contents block in every source file.
    Taking it in reopens that choice. `tools/before_writing.py` already
    names it and gives it once the file exists. Done when every source
    file in `app/backend/` and `app/ui/src/` follows it and a check
    fails when one does not.

    i. Done: the file copied unchanged from `wf-workflow`; `CLAUDE.md`
       and `REVIEW.md` name it with the code guide, and
       [[05-decisions]] #104 reopens #93.
    ii. A check for Python and TypeScript, named in `CONVENTIONS.md`
       and `COLLABORATION.md`.
    iii. The files that fail it fixed, folder by folder.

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

- **`app/backend/` grouped by role** — as `project010-rust-core`'s
  `crates/` is: `center/` (`project/`, `identity/`), `doors/` (`api/`,
  `storage/`, `model/`) and `tools/` (`seed/`), each with its readme,
  and a test that checks the import direction (the doors use the
  center, not the other way, except the decisions' named exceptions).
  Grouping only: the hall stays the domain, unlike rust-core's engine
  with domain adapters behind `port`, which would be a new
  architecture. After 93 to 99, so the folders' content sits right
  first.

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
- 92 — 2026-12-14 — What the model is sent: the hall's or Model's.
  Answered: the brief is built in the hall, and Model fits and sends
  it ([[05-decisions]] #100). The move is Step 100.
- 91 — 2026-12-14 — The hall's parts named for what they do, not for
  the screen. `backend/project/panes/` is gone: `create/` is
  `record/`, `canvas/` is `tree/`, `chat/` is `project/chat/` with
  `screen/chat_thread.py` moved up into it, and
  `undo_map_change()`/`redo_map_change()` are § 2 of
  `changes/undo.py`, so undo is one part. Readmes for `project/`,
  `record/`, `tree/`, `chat/` and `changes/` ([[05-decisions]] #96),
  their `__init__.py` docstrings one line. Imports, tests,
  `tools/project_check.py`, the readmes of `accounts/`, `node/` and
  `identity/`, UI comments naming backend paths, [[03-architecture]]
  § 1 and § 3, [[04-current-state]] § 2, [[chat]], and 53, 92, 93 and
  95 follow. Beyond the plan: `undo.py` passed through `tree/` between
  ii. and iv.; [[ui]] needed nothing (UI paths only); a stale path in
  `dataShapes.ts` fixed. Checked with `workflow.tools.project_check`
  (no problems), 185 tests passed, `tsc` clean. The review found
  `create/resolver.py` in `storage/project_persistence.py`, "panes" in
  `saved_trees/__init__.py`, and "canvas"/"chat panel" in
  `lifecycle.py` and `chat_thread.py` (fixed); readmes for
  `tree/add_folder/` and `chat/commands/`, and two outgrown first
  lines, went to Ideas.

## Parallel paths

Dual code is allowed; **unnamed** dual code is not. Update this table
when a path is deleted, rewired, or reclassified.

| # | Pair | Status | Where |
|---|---|---|---|
| P4 | Tree as text: indented labels vs ASCII tree | Deliberate, one per side | `project/node/tree_as_text.py` (`tree_lines()`, for the model) vs `ui/src/panes/canvas/copyAsText.ts` (clipboard); same walk, the model side cannot run in the browser and the clipboard should not need a server round trip |
| P5 | Event kind → word: Logs titles vs day tally | Deliberate, different grain | `project/timeline.py` `GROUPS` ("Map") vs `project/current_state/build_current_state.py` `_TALLY_WORDS` ("added", "removed", "imported"); a new event type goes in both, or it shows as Other / other |
| P7 | Popover dismiss (close on outside click / Esc) | Shared helper exists, four copies left | `shared/openPopover.ts` `openPopover()` is used by the confirmation (`shared/confirmPopover.ts`), Send to (`settings/sendTo.ts`) and the account switcher (`panes/create/accounts/accountSwitcher.ts`). The node ⋯ menu (`panes/canvas/drawNodes.ts`), the saved-tree picker (`panes/canvas/savedTrees/insertTree.ts`), + Add (`panes/canvas/addMenu.ts`) and the chat / menu (`panes/chat/commands/menu.ts`) still close themselves with their own code; each differs a little (scroll inside the picker, the menu's toggle) |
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
