// The calls for saved trees (doors/browser/routes/saved_trees.py): saving a
// node's tree, listing them, inserting one, and deleting one.

// Contents
//
// 1. Calls
//    - saveTree()
//    - fetchSavedTrees()
//    - insertSavedTree()
//    - deleteSavedTree()

import type { ProjectView, SavedTreeView } from "../dataShapes.js";
import { fetch, httpErrorMessage } from "./request.js";

// 1. Calls

/** Store this node and everything under it as structure (no ids). */
export async function saveTree(
  projectId: string,
  nodeId: string,
): Promise<SavedTreeView> {
  const res = await fetch(
    `/api/projects/${projectId}/map/${encodeURIComponent(nodeId)}/save-tree`,
    { method: "POST" },
  );
  if (!res.ok) {
    throw new Error(await httpErrorMessage(res));
  }
  return (await res.json()) as SavedTreeView;
}

/** The saved trees of this project's account, newest first. */
export async function fetchSavedTrees(
  projectId: string,
): Promise<SavedTreeView[]> {
  const res = await fetch(`/api/projects/${projectId}/saved-trees`);
  if (!res.ok) {
    throw new Error(await httpErrorMessage(res));
  }
  return (await res.json()) as SavedTreeView[];
}

/** Insert a saved tree as new nodes (fresh ids) under `parentId`, or
 *  at the top level when it is null. */
export async function insertSavedTree(
  projectId: string,
  treeId: string,
  parentId: string | null,
): Promise<ProjectView> {
  const body: { tree_id: string; parent_id?: string } = { tree_id: treeId };
  if (parentId) {
    body.parent_id = parentId;
  }
  const res = await fetch(`/api/projects/${projectId}/map/insert-tree`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!res.ok) {
    throw new Error(await httpErrorMessage(res));
  }
  return (await res.json()) as ProjectView;
}

export async function deleteSavedTree(
  projectId: string,
  treeId: string,
): Promise<void> {
  const res = await fetch(
    `/api/projects/${projectId}/saved-trees/${encodeURIComponent(treeId)}/delete`,
    { method: "POST" },
  );
  if (!res.ok) {
    throw new Error(await httpErrorMessage(res));
  }
}
