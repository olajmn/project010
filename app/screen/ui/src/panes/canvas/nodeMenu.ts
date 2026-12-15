// The ⋯ menu on a node, its box and what each item does: Add here, Remove,
// Move up/down, Rename, Talk about this, Paste structure, Save as tree,
// Insert saved tree.

// Contents
//
// 1. Types
//    - NodeMenuActionId
//    - NodeMenuContext
//
// 2. The menu
//    - NODE_MENU_ACTIONS
//    - buildNodeMenu()
//
// 3. Public API
//    - handleNodeMenuAction()

import type { ProjectView } from "../../dataShapes.js";
import type { MapFamilyNode } from "./nodeFamily.js";
import { moveNode } from "../../api/tree.js";
import { errorLine } from "../../shared/errorLine.js";
import { saveTreeFromNode } from "./savedTrees/saveTree.js";
import { openInsertTreePicker } from "./savedTrees/insertTree.js";
import { startNodeRename } from "./renameNode.js";

// 1. Types

export type NodeMenuActionId =
  | "register"
  | "remove"
  | "move_up"
  | "move_down"
  | "rename"
  | "analyze"
  | "paste"
  | "save_tree"
  | "insert_tree";

export type NodeMenuContext = {
  project: ProjectView;
  line: HTMLElement;
  projectMain: HTMLElement;
  chatInput: HTMLTextAreaElement;
  markSelected: (nodeId: string, note: string) => void;
  nodeLabel: (nodeId: string) => string;
  removeBead: (nodeId: string) => Promise<void>;
  openPaste: () => void;
  onUpdated: (updated: ProjectView) => void;
};

// 2. The menu

const NODE_MENU_ACTIONS: {
  id: NodeMenuActionId;
  label: string;
  detail: string;
}[] = [
  {
    id: "register",
    label: "Add here",
    detail: "You name a child under this node — no AI, just record it.",
  },
  {
    id: "remove",
    label: "Remove",
    detail: "Delete this node from the map.",
  },
  {
    id: "move_up",
    label: "Move up",
    detail: "Swap with the node above; everything under it moves along.",
  },
  {
    id: "move_down",
    label: "Move down",
    detail: "Swap with the node below; everything under it moves along.",
  },
  {
    id: "rename",
    label: "Rename",
    detail: "Give this node a new name; it stays the same node.",
  },
  {
    id: "analyze",
    label: "Talk about this",
    detail: "Focus chat on this node so you can ask what it means.",
  },
  {
    id: "paste",
    label: "Paste structure",
    detail: "Import a pasted outline or ASCII tree as children here.",
  },
  {
    id: "save_tree",
    label: "Save as tree",
    detail: "Keep this node and everything under it as a reusable structure.",
  },
  {
    id: "insert_tree",
    label: "Insert saved tree…",
    detail: "Add one of your saved trees under this node as new nodes.",
  },
];

/** The ⋯ menu's box, built each time it opens. */
export function buildNodeMenu(
  layout: MapFamilyNode,
  onPick: (action: NodeMenuActionId) => void,
): HTMLElement {
  const menu = document.createElement("div");
  menu.className = "progress-menu";
  menu.setAttribute("role", "menu");

  for (const action of NODE_MENU_ACTIONS) {
    const item = document.createElement("button");
    item.type = "button";
    item.className = "progress-menu-item";
    item.title = action.detail;
    item.dataset.action = action.id;

    item.textContent = action.label;

    // The first node cannot go up, the last cannot go down.
    const atEdge =
      (action.id === "move_up" && layout.siblingIndex === 0) ||
      (action.id === "move_down" && layout.isLastSibling);

    if (atEdge) {
      item.disabled = true;
    } else {
      item.addEventListener("click", () => onPick(action.id));
    }
    menu.appendChild(item);
  }
  return menu;
}

// 3. Public API

export async function handleNodeMenuAction(
  action: NodeMenuActionId,
  nodeId: string,
  ctx: NodeMenuContext,
): Promise<void> {
  const label = ctx.nodeLabel(nodeId);
  if (action === "register") {
    ctx.markSelected(nodeId, `Add under: ${label}`);
    const row = ctx.line.querySelector(
      `[data-node-id="${CSS.escape(nodeId)}"]`,
    );
    const form = row?.querySelector(
      ".progress-add-form",
    ) as HTMLFormElement | null;
    if (form) {
      form.hidden = false;
      const input = form.querySelector(
        ".progress-add-input",
      ) as HTMLInputElement | null;
      input?.focus();
    }
    return;
  }
  if (action === "remove") {
    await ctx.removeBead(nodeId);
    return;
  }
  if (action === "move_up" || action === "move_down") {
    const direction = action === "move_up" ? "up" : "down";
    try {
      ctx.onUpdated(await moveNode(ctx.project.project_id, nodeId, direction));
    } catch (err) {
      ctx.line.appendChild(errorLine((err as Error).message));
    }
    return;
  }
  if (action === "rename") {
    startNodeRename(nodeId, ctx);
    return;
  }
  if (action === "analyze") {
    ctx.markSelected(nodeId, `Talk about: ${label}`);
    ctx.chatInput.focus();
    return;
  }
  if (action === "paste") {
    ctx.markSelected(nodeId, `Will import under: ${label}`);
    ctx.openPaste();
    return;
  }
  if (action === "save_tree") {
    await saveTreeFromNode(nodeId, label, ctx);
    return;
  }
  if (action === "insert_tree") {
    ctx.markSelected(nodeId, `Insert a saved tree under: ${label}`);
    await openInsertTreePicker(nodeId, ctx);
  }
}
