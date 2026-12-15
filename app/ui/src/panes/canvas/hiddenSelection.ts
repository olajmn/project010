// A row hidden by the map's depth (− / +), and the nearest visible ancestor
// that stands in for it. When the selected node is hidden, that ancestor is
// marked as holding the selection rather than unfolding the map, so picking
// a node from the chat (an About frame) still shows where it is. Runs after
// a selection and after every depth change.

// Contents
//
// 1. Hidden selection
//    - MARK
//    - nearestVisibleRow()
//    - markHiddenSelection()

// 1. Hidden selection

const MARK = "has-hidden-selection";

/** `row` itself when visible, else its nearest visible ancestor, or null. */
export function nearestVisibleRow(
  mapEl: ParentNode,
  row: HTMLElement | null,
): HTMLElement | null {
  while (row && row.classList.contains("is-grain-hidden")) {
    const parentId = row.dataset.parentId;
    row = parentId
      ? (mapEl.querySelector(
          `.progress-row[data-node-id="${CSS.escape(parentId)}"]`,
        ) as HTMLElement | null)
      : null;
  }
  return row;
}

export function markHiddenSelection(mapEl: ParentNode): void {
  mapEl.querySelectorAll(`.progress-row.${MARK}`).forEach((row) => {
    row.classList.remove(MARK);
  });
  const hidden = mapEl.querySelector(
    ".progress-row.is-selected.is-grain-hidden",
  ) as HTMLElement | null;
  nearestVisibleRow(mapEl, hidden)?.classList.add(MARK);
}
