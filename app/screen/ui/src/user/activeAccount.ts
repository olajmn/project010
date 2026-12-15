// The active simulated account, and the last project opened under each
// account. Wire: account_id. Display: its name, or account <short id>
// without one (userLabel).

// Contents
//
// 1. Active account
//    - STORAGE_KEY
//    - getActiveUserId()
//    - setActiveUserId()
//    - AccountState
//    - activeAccount()
//    - syncActiveAccount()
//
// 2. Last project
//    - LAST_PROJECT_KEY_PREFIX
//    - getLastProjectId()
//    - setLastProjectId()
//
// 3. Label
//    - userLabel()

import { shortId } from "../ids.js";

// 1. Active account

const STORAGE_KEY = "activeAccountId";

export function getActiveUserId(): string | null {
  const raw = localStorage.getItem(STORAGE_KEY);
  return raw ? raw : null;
}

export function setActiveUserId(id: string | null): void {
  if (id == null) {
    localStorage.removeItem(STORAGE_KEY);
    return;
  }
  localStorage.setItem(STORAGE_KEY, id);
}

type AccountState = { id: string; archived?: boolean };

/** The live account the stored id names, or null. */
export function activeAccount<A extends AccountState>(accounts: A[]): A | null {
  const id = getActiveUserId();
  return accounts.find((a) => a.id === id && !a.archived) ?? null;
}

/** Keep the active account live: when it is gone, the newest live one
 *  takes its place (the server lists accounts oldest first), or none.
 *  Returns the active id. */
export function syncActiveAccount(accounts: AccountState[]): string | null {
  const active = activeAccount(accounts);
  if (active) return active.id;
  const live = accounts.filter((a) => !a.archived);
  const next = live.length > 0 ? live[live.length - 1].id : null;
  setActiveUserId(next);
  return next;
}

// 2. Last project

const LAST_PROJECT_KEY_PREFIX = "lastProjectId:";

/** Last project viewed under a given account — survives page refresh. */
export function getLastProjectId(userId: string): string | null {
  const raw = localStorage.getItem(LAST_PROJECT_KEY_PREFIX + userId);
  return raw ? raw : null;
}

export function setLastProjectId(userId: string, projectId: string | null): void {
  if (projectId == null) {
    localStorage.removeItem(LAST_PROJECT_KEY_PREFIX + userId);
    return;
  }
  localStorage.setItem(LAST_PROJECT_KEY_PREFIX + userId, projectId);
}

// 3. Label

/** Display name for one account — its name, or `account <short id>`
 *  when it has none. */
export function userLabel(user: { id: string; text?: string | null }): string {
  const t = user.text?.trim();
  if (t && t !== "user") return t;
  return `account ${shortId(user.id)}`;
}
