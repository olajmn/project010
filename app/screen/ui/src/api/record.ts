// The calls for a project's record (doors/browser/routes/record.py):
// listing projects, creating, renaming, laying away, restoring and
// deleting one, and its timeline.

// Contents
//
// 1. Calls
//    - fetchProjects()
//    - createProject()
//    - renameProject()
//    - archiveProject()
//    - fetchArchivedProjects()
//    - restoreProject()
//    - deleteProject()
//    - fetchProjectTimeline()

import type { LogEntry, ProjectView } from "../dataShapes.js";
import { fetch, httpErrorMessage } from "./request.js";

// 1. Calls

export async function fetchProjects(): Promise<ProjectView[]> {
  const res = await fetch("/api/projects");
  if (!res.ok) {
    throw new Error(`request failed: ${res.status}`);
  }
  return (await res.json()) as ProjectView[];
}

/** Mint a project: `text` is the name, canvas starts empty. */
export async function createProject(
  text: string,
  accountId: string,
): Promise<ProjectView> {
  const body = { text, account_id: accountId };
  const res = await fetch("/api/projects", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!res.ok) {
    throw new Error(await httpErrorMessage(res));
  }
  return (await res.json()) as ProjectView;
}

/** Replace the project's display name. Identity stays project_id. */
export async function renameProject(
  projectId: string,
  text: string,
): Promise<ProjectView> {
  const res = await fetch(`/api/projects/${projectId}/name`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text }),
  });
  if (!res.ok) {
    throw new Error(await httpErrorMessage(res));
  }
  return (await res.json()) as ProjectView;
}

export async function archiveProject(projectId: string): Promise<ProjectView> {
  const res = await fetch(`/api/projects/${projectId}/cancel`, { method: "POST" });
  if (!res.ok) {
    throw new Error(`request failed: ${res.status}`);
  }
  return (await res.json()) as ProjectView;
}

export async function fetchArchivedProjects(): Promise<ProjectView[]> {
  const res = await fetch("/api/projects/archived");
  if (!res.ok) {
    throw new Error(`request failed: ${res.status}`);
  }
  return (await res.json()) as ProjectView[];
}

export async function restoreProject(projectId: string): Promise<ProjectView> {
  const res = await fetch(`/api/projects/${projectId}/restore`, { method: "POST" });
  if (!res.ok) {
    throw new Error(await httpErrorMessage(res));
  }
  return (await res.json()) as ProjectView;
}

export async function deleteProject(projectId: string): Promise<void> {
  const res = await fetch(`/api/projects/${projectId}/delete`, { method: "POST" });
  if (!res.ok) {
    throw new Error(await httpErrorMessage(res));
  }
}

/** One project's full history, oldest first (ungrouped). */
export async function fetchProjectTimeline(
  projectId: string,
): Promise<LogEntry[]> {
  const res = await fetch(`/api/projects/${projectId}/timeline`);
  if (!res.ok) {
    throw new Error(await httpErrorMessage(res));
  }
  return (await res.json()) as LogEntry[];
}
