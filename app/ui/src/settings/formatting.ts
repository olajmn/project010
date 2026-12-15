// How the Settings pages write a date and a project's state in a row.

// Contents
//
// 1. Formatting
//    - shortDate()
//    - madeAndChanged()
//    - projectState()

import { dateText } from "../shared/dateText.js";

// 1. Formatting

/** "28 Sep 2026" for a saved time, or "" when there is none — the same
 *  shape as Current state (backend/project/current_state/build_current_state.py). */
export function shortDate(iso: string | null | undefined): string {
  if (!iso) return "";
  const when = new Date(iso);
  if (Number.isNaN(when.getTime())) return "";
  return dateText(when);
}

/** "made 3 Aug 2026 · changed 23 Oct 2026" for a project row; one date
 *  when both fall on the same day. */
export function madeAndChanged(
  started: string | null | undefined,
  changed: string | null | undefined,
): string {
  const made = shortDate(started ?? changed);
  const last = shortDate(changed);
  if (!last || last === made) return made ? `made ${made}` : "";
  return `made ${made} · changed ${last}`;
}

/** "Archived" or "Open": a project's state in Settings. */
export function projectState(project: { cancelled: boolean }): string {
  if (project.cancelled) return "Archived";
  return "Open";
}
