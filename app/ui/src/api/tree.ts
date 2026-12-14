// The calls for a project's tree (backend/api/routes/tree.py): adding,
// importing, removing, moving and renaming nodes, the paste preview, and
// the folder dialog.

import type { PastedNode, PastePreview, ProjectView } from "../dataShapes.js";
import { fetch, httpErrorMessage } from "./request.js";

export async function addNode(
  projectId: string,
  label: string,
  parentId?: string | null,
): Promise<ProjectView> {
  const body: { label: string; parent_id?: string } = { label };
  if (parentId) {
    body.parent_id = parentId;
  }
  const res = await fetch(`/api/projects/${projectId}/map`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!res.ok) {
    const detail = (await res.text()).trim();
    throw new Error(detail.slice(0, 200) || `request failed: ${res.status}`);
  }
  return (await res.json()) as ProjectView;
}

/** One place up or down among its siblings; id and children go with it. */
export async function moveNode(
  projectId: string,
  nodeId: string,
  direction: "up" | "down",
): Promise<ProjectView> {
  const res = await fetch(`/api/projects/${projectId}/map/${nodeId}/move-${direction}`, {
    method: "POST",
  });
  if (!res.ok) {
    const detail = (await res.text()).trim();
    throw new Error(detail.slice(0, 200) || `request failed: ${res.status}`);
  }
  return (await res.json()) as ProjectView;
}

/** A new name for one node; its id stays. Errors carry the server's
 *  reason (e.g. a sibling already has that name). */
export async function renameNode(
  projectId: string,
  nodeId: string,
  text: string,
): Promise<ProjectView> {
  const res = await fetch(`/api/projects/${projectId}/map/${nodeId}/rename`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text }),
  });
  if (!res.ok) {
    throw new Error(await httpErrorMessage(res));
  }
  return (await res.json()) as ProjectView;
}

export async function removeNode(projectId: string, nodeId: string): Promise<ProjectView> {
  const res = await fetch(`/api/projects/${projectId}/map/${nodeId}/remove`, {
    method: "POST",
  });
  if (!res.ok) {
    const detail = (await res.text()).trim();
    throw new Error(detail.slice(0, 200) || `request failed: ${res.status}`);
  }
  return (await res.json()) as ProjectView;
}

export async function pasteText(
  projectId: string,
  text: string,
  parentId?: string | null,
  unwrap = true,
): Promise<ProjectView> {
  const body: { text: string; parent_id?: string; unwrap: boolean } = {
    text,
    unwrap,
  };
  if (parentId) {
    body.parent_id = parentId;
  }
  const res = await fetch(`/api/projects/${projectId}/map/import`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!res.ok) {
    const detail = (await res.text()).trim();
    throw new Error(detail.slice(0, 200) || `request failed: ${res.status}`);
  }
  return (await res.json()) as ProjectView;
}

/** Dry-run parse_outline() both ways (title line dropped / kept) so
 * the paste form can show what would be created before committing -
 * no project needed, nothing saved. */
export async function previewPaste(text: string): Promise<PastePreview> {
  const res = await fetch("/api/parse-outline-preview", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text }),
  });
  if (!res.ok) {
    const detail = (await res.text()).trim();
    throw new Error(detail.slice(0, 200) || `request failed: ${res.status}`);
  }
  return (await res.json()) as PastePreview;
}

/** Import an already-built {"label", "children"} tree directly - no
 * text parsing, no unwrap guess - for when the caller already has the
 * exact shape the user chose (ui/'s preview, after toggling nodes
 * in/out). See import_map_outline()'s own `forest` param. */
export async function pasteNodes(
  projectId: string,
  nodes: PastedNode[],
  parentId?: string | null,
): Promise<ProjectView> {
  const body: { nodes: PastedNode[]; parent_id?: string } = { nodes };
  if (parentId) {
    body.parent_id = parentId;
  }
  const res = await fetch(`/api/projects/${projectId}/map/import`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!res.ok) {
    const detail = (await res.text()).trim();
    throw new Error(detail.slice(0, 200) || `request failed: ${res.status}`);
  }
  return (await res.json()) as ProjectView;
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

export async function addFolder(
  projectId: string,
  folder: string,
  parentId?: string | null,
): Promise<ProjectView> {
  const body: { path: string; parent_id?: string } = { path: folder };
  if (parentId) {
    body.parent_id = parentId;
  }
  const res = await fetch(`/api/projects/${projectId}/map/folder`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!res.ok) {
    const detail = (await res.text()).trim();
    throw new Error(detail.slice(0, 200) || `request failed: ${res.status}`);
  }
  return (await res.json()) as ProjectView;
}
