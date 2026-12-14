# Chat

A chat turn about one project: a message in, a reply out, both saved.

## What belongs here

- `reply.py`: one turn, a slash command or a model reply, saved as a line that keeps the tree as it is (`save_chat_turn()`, also used by the seed build).
- `commands/`: the slash commands (`/add`, `/select`, `/id`), one module each, routed by `_COMMANDS` in `commands/__init__.py`.
- `chat_thread.py`: the saved chat as a list of messages, for the page.

What it needs: Model (`model/client.py` sends, `model/brief/` packs what is sent), `record/resolver.py` for the project's history, `current_state/` for the summary the model is given, `tree/edit_map.py` for `/add`, `node/`, Identity and Storage. What it gives: the API's chat route and the thread on the page, and the chat turns of a seed build.

## Rules

- Only `reply.py` calls the model; the commands and the thread are plain code.
- A chat turn keeps the tree as it is; `/add` changes it through `tree/edit_map.py`.
- Nothing here imports from `backend/api/`.

## In the principle's words

A six relative to `backend/project/`, held by it. It holds two threes, `reply.py` and `chat_thread.py`, and `commands/`, a six relative to `chat/` that holds one three per command. It uses `tree/` and `record/`: relations across.
