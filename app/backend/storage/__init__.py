"""Storage: the portico to data/ (workflow/docs/03-architecture.md § 1),
JSON persistence only.

Projects: project_persistence.py
  (data/projects/{id}/current.json + events.jsonl).
Accounts: accounts_persistence.py (data/accounts.json).
An account's log: account_log_persistence.py
  (data/accounts/{account_id}/events.jsonl).
Saved trees: saved_trees_persistence.py (data/saved_trees.json).
The public demo's sandboxes: sandboxes.py. The time: clock.py.
Shared roots: paths.py. Log files: jsonl.py.

Does not interpret what it saves; what the records mean is the project's.
"""
