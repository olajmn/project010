"""
The routes, one file per part of the hall (backend/project/) they call.
Each route only reads the request (its body shape from
request_bodies.py), calls Project, and answers with
answers_to_browser.py's views (workflow/docs/03-architecture.md § 4).

record.py        - projects: list, create, rename, lay away, restore,
                   delete, timeline
tree.py          - a project's tree: node edits, outline preview, folder
changes.py       - undo and redo
saved_trees.py   - saved trees: list, save, insert, delete
chat.py          - one chat message
accounts.py      - accounts, and which account holds a project
setting.py       - the demo session and the model: the setting, not the hall
common.py        - fail() and the request readers the route files share

app.py (one level up) includes each file's router.
"""
