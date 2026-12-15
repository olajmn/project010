// ⋯ menu "Save as tree": store the node's subtree in the account's
// saved-tree library (backend project/saved_trees/). Only structure is
// kept — the nodes on the map are not linked to it afterwards.

// Contents
//
// 1. Save as tree
//    - saveTreeFromNode()

import { saveTree } from "../../../api/savedTrees.js";
import type { NodeMenuContext } from "../nodeMenu.js";

// 1. Save as tree

export async function saveTreeFromNode(
  nodeId: string,
  label: string,
  ctx: NodeMenuContext,
): Promise<void> {
  try {
    const saved = await saveTree(ctx.project.project_id, nodeId);
    const nodes = saved.node_count === 1 ? "1 node" : `${saved.node_count} nodes`;
    ctx.markSelected(nodeId, `Saved "${saved.name}" as a tree (${nodes}).`);
  } catch (err) {
    ctx.markSelected(nodeId, `Could not save "${label}": ${(err as Error).message}`);
  }
}
