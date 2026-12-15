/**
 * Who-under-who for the project map (parent / sibling / depth).
 * drawNodes and copyAsText read it, and lines/ the row attributes it
 * stamps; none re-derives hierarchy.
 */

// Contents
//
// 1. Node family
//    - MapFamilyNode
//    - layoutFamily()
//    - familyById()
//    - applyFamilyAttrs()
//    - asciiStem()

import type { MapNode } from "../../dataShapes.js";

// 1. Node family

/** One node as the drawer/exporter needs to understand it. */
export interface MapFamilyNode {
  id: string;
  label: string;
  /** 0 = under project name; 1+ = nested. */
  depth: number;
  /** null = direct child of the project name. */
  parentId: string | null;
  siblingIndex: number;
  isLastSibling: boolean;
  hasChildren: boolean;
  /**
   * For each ancestor from root toward parent: whether that ancestor
   * still has later siblings (classic ASCII │ column).
   */
  ancestorContinues: boolean[];
}

/** Flat, pre-order walk of the tree under the title. */
export function layoutFamily(
  middle: MapNode[],
  parentId: string | null = null,
  depth = 0,
  ancestorContinues: boolean[] = [],
): MapFamilyNode[] {
  const out: MapFamilyNode[] = [];
  const count = middle.length;
  middle.forEach((node, i) => {
    const isLast = i === count - 1;
    const hasChildren = node.children.length > 0;
    const entry: MapFamilyNode = {
      id: node.id,
      label: node.label,
      depth,
      parentId,
      siblingIndex: i,
      isLastSibling: isLast,
      hasChildren,
      ancestorContinues: ancestorContinues.slice(),
    };
    out.push(entry);
    if (hasChildren) {
      out.push(
        ...layoutFamily(node.children, node.id, depth + 1, [
          ...ancestorContinues,
          !isLast,
        ]),
      );
    }
  });
  return out;
}

/** Index by id for DOM / SVG lookups. */
export function familyById(
  layout: MapFamilyNode[],
): Map<string, MapFamilyNode> {
  return new Map(layout.map((n) => [n.id, n]));
}

/** Stamp the node's id, depth and parent on its map row. */
export function applyFamilyAttrs(
  row: HTMLElement,
  node: MapFamilyNode,
): void {
  row.dataset.nodeId = node.id;
  row.dataset.depth = String(node.depth);
  row.dataset.parentId = node.parentId ?? "";
}

/** Classic ASCII stem before ├── / └── for this family node. */
export function asciiStem(node: MapFamilyNode): string {
  return node.ancestorContinues
    .map((continues) => (continues ? "│   " : "    "))
    .join("");
}
