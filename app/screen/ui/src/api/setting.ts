// The calls for the setting (doors/browser/routes/setting.py and the demo's
// login): whether the server runs as the public demo, logging in and
// out, which model answers, and the folder dialog on the server's machine.

// Contents
//
// 1. Calls
//    - fetchSession()
//    - logIn()
//    - logOut()
//    - fetchModel()
//    - chooseFolder()

import type { ModelView, SessionView } from "../dataShapes.js";
import { fetch, httpErrorMessage } from "./request.js";

// 1. Calls

/** Whether the server runs in demo mode (login, sandboxes). */
export async function fetchSession(): Promise<SessionView> {
  const res = await fetch("/api/session");
  if (!res.ok) {
    throw new Error(`request failed: ${res.status}`);
  }
  return (await res.json()) as SessionView;
}

export async function logIn(password: string): Promise<void> {
  const res = await fetch("/api/login", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ password }),
  });
  if (!res.ok) {
    throw new Error(await httpErrorMessage(res));
  }
}

export async function logOut(): Promise<void> {
  await fetch("/api/logout", { method: "POST" });
}

/** The provider, model and temperature (Settings → General). */
export async function fetchModel(): Promise<ModelView> {
  const res = await fetch("/api/model");
  if (!res.ok) {
    throw new Error(`request failed: ${res.status}`);
  }
  return (await res.json()) as ModelView;
}

/** macOS folder dialog. Empty string means the user cancelled. */
export async function chooseFolder(): Promise<string> {
  const res = await fetch("/api/choose-folder", { method: "POST" });
  if (!res.ok) {
    const detail = (await res.text()).trim();
    throw new Error(detail.slice(0, 200) || `request failed: ${res.status}`);
  }
  const body = (await res.json()) as { path?: string };
  return body.path ?? "";
}
