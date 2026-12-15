"""
The routes for accounts: listing, creating, renaming, laying away,
restoring and deleting one, its log, and which account holds a project.
"""

# Contents
#
# 1. Routes
#    - router
#    - get_accounts()
#    - post_create_account()
#    - get_account_log()
#    - post_rename_account()
#    - post_archive_account()
#    - post_restore_account()
#    - post_delete_account()
#    - post_project_owner()
#    - _account_or_404()

from typing import Annotated

from fastapi import APIRouter, Body

from backend.api.answers_to_browser import account_view, project_view
from backend.api.request_bodies import ProjectOwner, TextBody
from backend.api.routes.common import fail, text
from backend.project.accounts.account_log import account_log
from backend.project.accounts.accounts import (
    StillHoldsProjects,
    archive_account,
    create_account,
    delete_account,
    get_account,
    load_accounts,
    rename_account,
    restore_account,
)
from backend.project.accounts.project_account import set_project_user

# 1. Routes

router = APIRouter()


@router.get("/api/accounts")
def get_accounts() -> list:
    return [account_view(a) for a in load_accounts()]


@router.post("/api/accounts")
def post_create_account(
    body: Annotated[TextBody, Body(default_factory=TextBody)],
) -> dict:
    return account_view(create_account(text(body)))


@router.get("/api/accounts/{account_id}/log")
def get_account_log(account_id: str) -> list:
    if get_account(account_id) is None:
        raise fail(404, "no such account")
    return account_log(account_id)


@router.post("/api/accounts/{account_id}/rename")
def post_rename_account(
    account_id: str, body: Annotated[TextBody, Body(default_factory=TextBody)]
) -> dict:
    if body.text is None:
        raise fail(400, "missing text")
    return _account_or_404(rename_account(account_id, body.text))


@router.post("/api/accounts/{account_id}/archive")
def post_archive_account(account_id: str) -> dict:
    return _account_or_404(archive_account(account_id))


@router.post("/api/accounts/{account_id}/restore")
def post_restore_account(account_id: str) -> dict:
    return _account_or_404(restore_account(account_id))


@router.post("/api/accounts/{account_id}/delete")
def post_delete_account(account_id: str) -> dict:
    try:
        return _account_or_404(delete_account(account_id))
    except StillHoldsProjects:
        raise fail(409, "the account still holds projects") from None


@router.post("/api/projects/{project_id}/user")
def post_project_owner(
    project_id: str, body: Annotated[ProjectOwner, Body(default_factory=ProjectOwner)]
) -> dict:
    record = set_project_user(project_id, body.account_id)
    if record is None:
        raise fail(404, "no such project or user")
    return project_view(record)


def _account_or_404(account: dict | None) -> dict:
    if account is None:
        raise fail(404, "no such account")
    return account_view(account)
