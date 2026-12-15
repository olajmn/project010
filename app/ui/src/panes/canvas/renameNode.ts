// ⋯ Rename: the node's name is edited in place (shared/editInPlace.ts). The
// node keeps its id, so its chat turns stay attached
// (workflow/docs/05-decisions.md #52, #71).

// Contents
//
// 1. Rename
//    - RenameNodeContext
//    - startNodeRename()

import type { ProjectView } from "../../dataShapes.js";
import { renameNode } from "../../api/tree.js";
import { editInPlace } from "../../shared/editInPlace.js";
import { errorLine } from "../../shared/errorLine.js";

// 1. Rename

export type RenameNodeContext = {
  project: ProjectView;
  line: HTMLElement;
  onUpdated: (updated: ProjectView) => void;
};

export function startNodeRename(nodeId: string, ctx: RenameNodeContext): void {
  const row = ctx.line.querySelector(
    `.progress-row[data-node-id="${CSS.escape(nodeId)}"]`,
  );
  const nameEl = row?.querySelector(
    ".progress-bead-btn, .progress-bead-label",
  ) as HTMLElement | null;
  if (!row || !nameEl || row.querySelector(".progress-node-rename")) return;

  editInPlace(nameEl, {
    value: nameEl.dataset.label ?? nameEl.textContent ?? "",
    className: "progress-node-rename",
    ariaLabel: "Node name",
    onSave: async (name) => {
      try {
        ctx.onUpdated(await renameNode(ctx.project.project_id, nodeId, name));
      } catch (err) {
        // e.g. a sibling already has that name; shown under the node.
        const error = errorLine((err as Error).message);
        row.appendChild(error);
        window.setTimeout(() => error.remove(), 4000);
        throw err;
      }
    },
  });
}
