# API

The way in from the browser: each request is read, passed to the hall (`center/`), and answered as JSON, and the page's own files are sent.

## What belongs here

- `app.py`: the FastAPI app: the demo checks in front, plain-text errors, the routes, and the page files.
- `routes/`: the routes, one file per part of the hall they call, and `common.py`, what they share.
- `request_bodies.py`: the JSON each POST sends, one model per kind of request.
- `answers_to_browser.py`: the data sent back for the screen: a project, its map tree, the chat.
- `files_to_browser.py`: the app's own HTML, JavaScript and CSS, found for `app.py` to send; not data.

What it needs: the hall for everything done to a project, the demo's checks (`screen/demo/`) and the folder walk (`doors/folders/`). What it gives: the app `app/server.py` serves, and every answer `app/screen/ui/src/api/` reads.

## Rules

- No product rules here; those are in the hall. A route reads the request, calls the hall, and shapes the answer.
- The API reaches Storage and Model only through the hall, except for the setting: the demo's check, which it runs (`screen/demo/check.py`), points Storage at a visitor's sandbox (`workflow/docs/05-decisions.md` #98), and `routes/setting.py` reads the provider, model and temperature from `doors/model/client.py` (#99).
- Nothing in the hall imports from here.

## In the principle's words

- **Word:** a portico
- **Relative to:** `doors/`, where it is a six
- **Test:** the browser reaches the hall only through it (A portico)
- **Held by:** `doors/`
- **Holds:** relative to itself it is the nine: one six, `routes/`, and four threes directly, `app.py`, `request_bodies.py`, `answers_to_browser.py` and `files_to_browser.py`, which the Nine test does not allow; they stay, as `center/timeline.py` does in the hall.
