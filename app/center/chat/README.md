# Chat

A chat turn about one project: a message in, a reply out, both saved.

## What belongs here

- `reply.py`: one turn, a slash command or a model reply, saved as a line that keeps the tree as it is (`save_chat_turn()`, also used by the seed build).
- `commands/`: the slash commands (`/add`, `/select`, `/id`), one module each, routed by `_COMMANDS` in `commands/__init__.py`.
- `chat_thread.py`: the saved chat as a list of messages, for the page.
- `conversation.py`: what the model is sent, built from the project; `chat_prompt.py`: the fixed instructions at its start.

What it needs: Model (`doors/model/client.py` sends, `faculties/budget.py` fits what is sent), `record/resolver.py` for the project's history, `current_state/` for the summary the model is given, `tree/edit_map.py` for `/add`, `node/`, Identity and Storage. What it gives: the API's chat route and the thread on the page, and the chat turns of a seed build.

## Rules

- Only `reply.py` calls the model; the commands, the thread and `conversation.py` are plain code.
- A chat turn keeps the tree as it is; `/add` changes it through `tree/edit_map.py`.
- Nothing here imports from `doors/browser/`.

## In the principle's words

A six relative to `center/`, held by it. It holds four threes, `reply.py`, `chat_thread.py`, `conversation.py` and `chat_prompt.py`, and `commands/`, a six relative to `chat/` that holds one three per command. It uses `tree/` and `record/`: relations across.
