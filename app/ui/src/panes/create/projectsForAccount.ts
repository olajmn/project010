// Which projects belong to the active account, and which one to open.

// Contents
//  1. Filter
//      - projectsForActiveUser()
//  2. Selection
//      - projectToOpen()

import { projectsChronologicalForUser } from "../../shared/projectOrder.js";
import { getActiveUserId, getLastProjectId } from "../../user/activeAccount.js";
import type { ProjectView } from "../../dataShapes.js";

// 1. Filter

/** Projects owned by the active simulated user (account_id). */
export function projectsForActiveUser(projects: ProjectView[]): ProjectView[] {
  return projectsChronologicalForUser(projects, getActiveUserId());
}

// 2. Selection

/** The project to open: `currentId` while it is under the active account;
 *  otherwise the last one seen under that account, or its newest, or
 *  none. */
export function projectToOpen(projects: ProjectView[], currentId: string | null): string | null {
  const visible = projectsForActiveUser(projects);
  if (currentId !== null && visible.some((p) => p.project_id === currentId)) {
    return currentId;
  }
  const activeUserId = getActiveUserId();
  const lastId = activeUserId !== null ? getLastProjectId(activeUserId) : null;
  const resumed = visible.find((p) => p.project_id === lastId);
  if (resumed) return resumed.project_id;
  return visible.length > 0 ? visible[visible.length - 1].project_id : null;
}

