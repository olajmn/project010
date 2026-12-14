// Which projects belong to the active account, and which one to open.

// Contents
//  1. Filter
//      - projectsForActiveUser()
//  2. Selection
//      - ensureSelectionInActiveUser()

import { projectsChronologicalForUser } from "../../shared/projectOrder.js";
import { getActiveUserId, getLastProjectId } from "../../user/activeAccount.js";
import type { ProjectView } from "../../dataShapes.js";

// 1. Filter

/** Projects owned by the active simulated user (account_id). */
export function projectsForActiveUser(projects: ProjectView[]): ProjectView[] {
  return projectsChronologicalForUser(projects, getActiveUserId());
}

// 2. Selection

export type SelectionState = {
  selectedId: string | null;
  selectedNodeId: string | null;
  selectedNodeLabel: string | null;
  /** A selected day of changes (YYYY-MM-DD); never set with a node. */
  selectedDay: string | null;
};

/**
 * If the current selection is not under the active account, pick the
 * last project seen under that account (or newest). Clears node focus
 * when the project changes. Mutates `state` in place.
 */
export function ensureSelectionInActiveUser(
  projects: ProjectView[],
  state: SelectionState,
): void {
  const visible = projectsForActiveUser(projects);
  if (
    state.selectedId !== null
    && visible.some((p) => p.project_id === state.selectedId)
  ) {
    return;
  }
  const activeUserId = getActiveUserId();
  const lastId = activeUserId !== null ? getLastProjectId(activeUserId) : null;
  const resumed = visible.find((p) => p.project_id === lastId);
  state.selectedId = resumed
    ? resumed.project_id
    : visible.length > 0
      ? visible[visible.length - 1].project_id
      : null;
  state.selectedNodeId = null;
  state.selectedNodeLabel = null;
  state.selectedDay = null;
}

