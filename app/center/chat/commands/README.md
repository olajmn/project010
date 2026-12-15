# Commands

The chat's slash commands: a message that starts with `/` runs a command instead of going to the model.

## What belongs here

- `__init__.py`: `try_command()`, which finds the command and runs it, and the table of commands and their aliases.
- `add.py`: `/add`, a new node under the focus or under a named path.
- `select.py`: `/select`, focus a node by its label path.
- `node_id.py`: `/id`, the selected node's short id.
- `node_path.py`: reading a label path from a command's text, shared by the commands; `faculties/tree_text/` finds the id at it.
- `result.py`: `CommandResult`, what a command returns: the reply, and what to save or select.

What it needs: `center/node/` to find a node, `center/tree/edit_map.py` for `/add`, and Identity for `/id`'s short id. What it gives: `try_command()` to `chat/reply.py`, which saves the turn.

## Rules

- No command calls the model.
- A new command is one file and one entry in `_COMMANDS`; the UI's list is `app/screen/ui/src/panes/chat/commands/catalog.ts`.

## In the principle's words

- **Word:** a six
- **Relative to:** `center/chat/`
- **Test:** the files it holds are made and checked without it (Six)
- **Held by:** `center/chat/`
- **Holds:** its files, as threes
