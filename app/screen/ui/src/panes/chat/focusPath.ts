/**
 * Chat placeholder and frame names for what the chat is about: a
 * selected map node, or a selected day of changes.
 */

// Contents
//
// 1. Placeholders and names
//    - focusPathPlaceholder()
//    - changesDayName()
//    - dayFocusPlaceholder()

import { dateText } from "../../shared/dateText.js";

// 1. Placeholders and names

/** Placeholder for the focused node label — e.g. `Talk about 2…`. */
export function focusPathPlaceholder(label: string): string {
  const name = (label || "").trim() || "this";
  return `Talk about ${name}…`;
}

/** "changes on 27 Sep" for a YYYY-MM-DD day — the same wording the
 * backend tags the model's history with (build_current_state.day_name()). */
export function changesDayName(day: string): string {
  const [y, m, d] = day.split("-").map(Number);
  if (!y || !m || !d || m > 12) return `changes on ${day}`;
  return `changes on ${dateText(new Date(y, m - 1, d), y !== new Date().getFullYear())}`;
}

/** Placeholder while a day of changes is selected. */
export function dayFocusPlaceholder(day: string): string {
  return `Talk about ${changesDayName(day)}…`;
}
