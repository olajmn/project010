// How the Settings pages write a date and a project's state in a row.

const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

/** "28 Sep 2026" — dates in Settings rows, the same shape as Current
 *  state (backend/project/current_state/build_current_state.py). Spelled out here
 *  rather than toLocaleDateString, which gives "Sept" in some browsers. */
export function shortDate(iso: string | null | undefined): string {
  if (!iso) return "";
  const when = new Date(iso);
  if (Number.isNaN(when.getTime())) return "";
  return `${when.getDate()} ${MONTHS[when.getMonth()]} ${when.getFullYear()}`;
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
