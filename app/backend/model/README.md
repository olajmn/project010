# Model

The way in to the language model: a whole chat in, raw text out. What the model is sent is built in the hall (`project/chat/conversation.py`); here it is fitted to the model's context and sent.

## What belongs here

- `budget.py`: fits a prompt into the model's context before it is sent, so nothing is cut off by the model itself.
- `client.py`: the one place every model call passes through, and the one place the provider, the model and the temperature are named.
- `openrouter.py`: OpenRouter's chat API, the hosted provider used when `CHAT_PROVIDER=openrouter` is set, as in the public demo; Ollama is used otherwise.

What it needs: the provider, Ollama on this machine or OpenRouter. What it gives: `send_chat()` and the size limits to `project/chat/`, and which provider and model answer to `api/routes/setting.py` (`workflow/docs/05-decisions.md` #99).

## Rules

- Nothing here imports the hall or the API: the hall imports Model, never the other way (`workflow/docs/05-decisions.md` #100).
- A provider is swapped in `client.py` alone.

## In the principle's words

- **Word:** a portico
- **Relative to:** `app/backend/`, where it is a six
- **Test:** the language model reaches the hall only through it (A portico)
- **Held by:** `app/backend/`
- **Holds:** its files, as threes
