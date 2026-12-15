// The call for a project's changes (doors/browser/routes/changes.py): undo
// and redo of map changes.

// Contents
//
// 1. Calls
//    - undoMapChange()

import type { ProjectView } from "../dataShapes.js";
import { fetch } from "./request.js";

// 1. Calls

/** Undo (or redo) the latest map change made after log line `since`
 *  (panes/canvas/undo.ts). */
export async function undoMapChange(
  projectId: string,
  since: number,
  redo = false,
): Promise<ProjectView> {
  const res = await fetch(`/api/projects/${projectId}/${redo ? "redo" : "undo"}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ since }),
  });
  if (!res.ok) {
    const detail = (await res.text()).trim();
    throw new Error(detail.slice(0, 200) || `request failed: ${res.status}`);
  }
  return (await res.json()) as ProjectView;
}
