"""
The door between the browser and the rest of the backend.

app.py                   - the FastAPI app: the demo checks, plain-text
                           errors, the routes, and the page files
routes/                  - the routes, one file per part of the hall:
                           each gets a request from the browser (e.g.
                           "Send was pressed") and runs the right
                           function for it
request_bodies.py        - the shape of the JSON each POST sends
answers_to_browser.py    - shapes the data sent back for the screen:
                           project, map tree, chat
files_to_browser.py      - finds the app's own files (HTML, JavaScript,
                           CSS) for app.py to send — not data

No product rules live here; those are in backend/project/.
"""
