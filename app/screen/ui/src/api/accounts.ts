// The calls for accounts (doors/browser/routes/accounts.py): listing,
// creating, renaming, laying away, restoring and deleting one, its log,
// and which account holds a project.

// Contents
//
// 1. Calls
//    - fetchAccounts()
//    - createAccount()
//    - renameAccount()
//    - archiveAccount()
//    - restoreAccount()
//    - deleteAccount()
//    - fetchAccountLog()
//    - setProjectUser()

import type { AccountView, LogEntry, ProjectView } from "../dataShapes.js";
import { fetch, httpErrorMessage } from "./request.js";

// 1. Calls

export async function fetchAccounts(): Promise<AccountView[]> {
  const res = await fetch("/api/accounts");
  if (!res.ok) {
    throw new Error(`request failed: ${res.status}`);
  }
  return (await res.json()) as AccountView[];
}

export async function createAccount(text: string): Promise<AccountView> {
  const res = await fetch("/api/accounts", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text }),
  });
  if (!res.ok) {
    throw new Error(await httpErrorMessage(res));
  }
  return (await res.json()) as AccountView;
}

export async function renameAccount(
  accountId: string,
  text: string,
): Promise<AccountView> {
  const res = await fetch(`/api/accounts/${accountId}/rename`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text }),
  });
  if (!res.ok) {
    throw new Error(await httpErrorMessage(res));
  }
  return (await res.json()) as AccountView;
}

export async function archiveAccount(accountId: string): Promise<AccountView> {
  const res = await fetch(`/api/accounts/${accountId}/archive`, { method: "POST" });
  if (!res.ok) {
    throw new Error(`request failed: ${res.status}`);
  }
  return (await res.json()) as AccountView;
}

export async function restoreAccount(accountId: string): Promise<AccountView> {
  const res = await fetch(`/api/accounts/${accountId}/restore`, { method: "POST" });
  if (!res.ok) {
    throw new Error(await httpErrorMessage(res));
  }
  return (await res.json()) as AccountView;
}

export async function deleteAccount(accountId: string): Promise<AccountView> {
  const res = await fetch(`/api/accounts/${accountId}/delete`, { method: "POST" });
  if (!res.ok) {
    throw new Error(await httpErrorMessage(res));
  }
  return (await res.json()) as AccountView;
}

/** What one account has and has had, oldest first. */
export async function fetchAccountLog(accountId: string): Promise<LogEntry[]> {
  const res = await fetch(`/api/accounts/${accountId}/log`);
  if (!res.ok) {
    throw new Error(await httpErrorMessage(res));
  }
  return (await res.json()) as LogEntry[];
}

export async function setProjectUser(projectId: string, accountId: string): Promise<ProjectView> {
  const res = await fetch(`/api/projects/${projectId}/user`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ account_id: accountId }),
  });
  if (!res.ok) {
    throw new Error(await httpErrorMessage(res));
  }
  return (await res.json()) as ProjectView;
}
