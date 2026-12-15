"""
The HTTP API as a FastAPI app: the demo checks in front, plain-text
errors, the routes from routes/, and the page files last.

Errors are plain text with the reason as the body, because the UI shows
it as-is. The interactive reference of every route is at /docs.
"""

# Contents
#
# 1. App and errors
#    - app
#    - _demo_mode()
#    - _plain_error()
#    - _invalid_request()
#
# 2. Routes
#
# 3. Page files
#    - get_page_file()
#    - post_unknown()

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, PlainTextResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from doors.browser.files_to_browser import CONTENT_TYPES, find_file
from doors.browser.routes import (
    accounts,
    changes,
    chat,
    record,
    saved_trees,
    setting,
    tree,
)
from doors.browser.routes.common import fail
from screen import demo
from screen.demo.middleware import demo_guard

# ============================================================
# 1. App and errors
# ============================================================

# The route reference (/docs, /openapi.json) is for local work; the
# public demo shows nothing before login.
app = FastAPI(
    title="project010",
    redoc_url=None,
    docs_url=None if demo.ENABLED else "/docs",
    openapi_url=None if demo.ENABLED else "/openapi.json",
)


@app.middleware("http")
async def _demo_mode(request: Request, call_next):
    """The demo checks in front of every request (workflow/docs/demo.md); off
    unless DEMO_MODE is set."""
    if not demo.ENABLED:
        return await call_next(request)
    return await demo_guard(request, call_next)


@app.exception_handler(StarletteHTTPException)
def _plain_error(request: Request, error: StarletteHTTPException) -> PlainTextResponse:
    return PlainTextResponse(str(error.detail), status_code=error.status_code)


@app.exception_handler(RequestValidationError)
def _invalid_request(
    request: Request, error: RequestValidationError
) -> PlainTextResponse:
    """A path that does not fit a route's types is a route that does not
    exist (404); a body that is not JSON, or not the expected shape, is 400."""
    problems = error.errors()
    if any(p.get("loc", ("",))[0] == "path" for p in problems):
        return PlainTextResponse("Not Found", status_code=404)
    if any(p.get("type") == "json_invalid" for p in problems):
        return PlainTextResponse("invalid JSON", status_code=400)
    return PlainTextResponse("invalid request", status_code=400)


# ============================================================
# 2. Routes
# ============================================================

for _routes in (record, tree, changes, saved_trees, chat, accounts, setting):
    app.include_router(_routes.router)


# ============================================================
# 3. Page files
# ============================================================


@app.get("/{path:path}", include_in_schema=False)
def get_page_file(path: str) -> FileResponse:
    """The UI's own files from app/screen/ui/; "/" opens index.html. Fetched
    again every time, so a rebuilt ui/dist/ module is never stale."""
    file_path = find_file(path or "index.html")
    if file_path is None:
        raise fail(404, "Not Found")
    return FileResponse(
        file_path,
        media_type=CONTENT_TYPES.get(file_path.suffix, "application/octet-stream"),
        headers={"Cache-Control": "no-cache"},
    )


@app.post("/{path:path}", include_in_schema=False)
def post_unknown(path: str) -> None:
    """Without this, an unknown POST address would match the GET route
    above and answer 405 instead of 404."""
    raise fail(404, "Not Found")
