// The call for the chat (doors/browser/routes/chat.py): one message in, the
// project with the reply out.

// Contents
//
// 1. Calls
//    - sendChatMessage()

import type { ProjectView } from "../dataShapes.js";
import { fetch, httpErrorMessage } from "./request.js";

// 1. Calls

export async function sendChatMessage(
  projectId: string,
  text: string,
  focusLabel?: string | null,
  focusNodeId?: string | null,
  focusDay?: string | null,
  aboutRemoved?: boolean,
): Promise<ProjectView> {
  const body: {
    text: string;
    focus_label?: string;
    focus_node_id?: string;
    focus_day?: string;
    about_removed?: boolean;
  } = { text };
  if (aboutRemoved) {
    body.about_removed = true;
  }
  if (focusLabel) {
    body.focus_label = focusLabel;
  }
  if (focusNodeId) {
    body.focus_node_id = focusNodeId;
  }
  if (focusDay) {
    body.focus_day = focusDay;
  }
  const res = await fetch(`/api/projects/${projectId}/chat`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!res.ok) {
    throw new Error(await httpErrorMessage(res));
  }
  return (await res.json()) as ProjectView;
}
