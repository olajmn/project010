// One chat message row: "You" / "Agent" label, the text, and — when the
// message has a time — a small time under it, like a messaging app. A
// "note" (e.g. a rename) is a quiet line instead.
// Used by the thread (showOnlyThis.ts).

// Contents
//
// 1. Rows
//    - messageRow()
//    - noteRow()
//
// 2. Time
//    - timeElement()
//    - shortTime()

import type { ChatMessage } from "../../dataShapes.js";
import { clockTime, dateText } from "../../shared/dateText.js";

// 1. Rows

export function messageRow(
  message: Pick<ChatMessage, "role" | "text" | "at">,
): HTMLDivElement {
  if (message.role === "note") return noteRow(message);
  const row = document.createElement("div");
  row.className = `message message-${message.role === "user" ? "you" : "agent"}`;
  const label = document.createElement("span");
  label.className = "who";
  label.textContent = message.role === "user" ? "You" : "Agent";
  const body = document.createElement("div");
  body.className = "body";
  const text = document.createElement("span");
  text.className = "text";
  text.textContent = message.text;
  body.append(text);
  const time = timeElement(message.at, "");
  if (time) {
    time.className = "when";
    body.append(time);
  }
  row.append(label, body);
  return row;
}

/** A quiet line inside the thread (e.g. "Renamed from … to …"): no
 *  You / Agent label, just the text and its time. */
function noteRow(message: Pick<ChatMessage, "text" | "at">): HTMLDivElement {
  const row = document.createElement("div");
  row.className = "message-note";
  const text = document.createElement("span");
  text.textContent = message.text;
  row.append(text);
  const time = timeElement(message.at, " · ");
  if (time) row.append(time);
  return row;
}

// 2. Time

/** A message's time after `prefix`, with the full time on hover; null
 *  when it has none. */
function timeElement(at: string | undefined, prefix: string): HTMLTimeElement | null {
  if (!at) return null;
  const when = new Date(at);
  if (Number.isNaN(when.getTime())) return null;
  const time = document.createElement("time");
  time.dateTime = at;
  time.textContent = `${prefix}${shortTime(when)}`;
  time.title = when.toLocaleString();
  return time;
}

/** "20:27" today, "25 Sep 20:27" earlier this year, with the year before that. */
function shortTime(when: Date): string {
  const now = new Date();
  const clock = clockTime(when);
  if (when.toDateString() === now.toDateString()) return clock;
  return `${dateText(when, when.getFullYear() !== now.getFullYear())} ${clock}`;
}
