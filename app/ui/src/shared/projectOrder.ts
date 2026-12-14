// An account's projects in order, and a project's short id for the map.
// project_id is the wire identity; the map chrome shows its short form.

// Contents
//  1. Order
//      - projectsChronologicalForUser()
//      - projectsNewestFirst()
//  2. Labels (map chrome)
//      - projectChromeId()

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

/** Newest on top for sidebar display. */
export function projectsNewestFirst(
  chronological: ProjectView[],
): ProjectView[] {
  return chronological.slice().reverse();
}

// 2. Labels

/** Map bead / copy chrome: the project's short id. */
export function projectChromeId(project: ProjectView): string {
  return shortId(project.project_id);
}
