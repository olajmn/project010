// An account's projects in order, and a project's short id for the map.

// Contents
//
// 1. Order
//    - projectsChronologicalForUser()
//
// 2. Labels
//    - projectShortId()

import type { ProjectView } from "../dataShapes.js";
import { shortId } from "../ids.js";

// 1. Order

/** Active user's projects, oldest-first (by started_at, an ISO time). */
export function projectsChronologicalForUser(
  projects: ProjectView[],
  userId: string | null,
): ProjectView[] {
  if (userId === null) return [];
  return projects
    .filter((p) => p.account_id === userId)
    .slice()
    .sort((a, b) => (a.started_at ?? "").localeCompare(b.started_at ?? ""));
}

// 2. Labels

/** The project's short id, shown above its name on the map and in its
 *  copied text. */
export function projectShortId(project: ProjectView): string {
  return shortId(project.project_id);
}
