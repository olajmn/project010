// The "Add" button in the bar under the map: one menu for the ways to add
// many nodes at once (paste an outline, a folder, a saved tree), instead
// of one button each. Opened as a popover (shared/openPopover.ts), with
// the node ⋯ menu's look (.progress-menu).

// Contents
//
// 1. Types
//    - AddMenuItem
//
// 2. Public API
//    - buildAddMenu()

import { setTip } from "../../shell/tip.js";
import { openPopover } from "../../shared/openPopover.js";

// 1. Types

export type AddMenuItem = {
  label: string;
  detail: string;
  run: (anchor: HTMLElement) => void;
};

// 2. Public API

export function buildAddMenu(items: AddMenuItem[]): HTMLButtonElement {
  const button = document.createElement("button");
  button.type = "button";
  button.className = "map-copy-button";
  button.textContent = "+ Add";
  // At the bar's left edge: label starts at the button, not centred.
  setTip(button, "Add many nodes", "above", "start");
  button.setAttribute("aria-haspopup", "true");
  button.setAttribute("aria-expanded", "false");

  let close: (() => void) | null = null;
  const closed = (): void => {
    close = null;
    button.setAttribute("aria-expanded", "false");
  };

  button.addEventListener("click", () => {
    if (close) {
      close();
      closed();
      return;
    }
    const menu = document.createElement("div");
    menu.className = "progress-menu";
    menu.setAttribute("role", "menu");
    for (const item of items) {
      const row = document.createElement("button");
      row.type = "button";
      row.className = "progress-menu-item";
      row.textContent = item.label;
      row.title = item.detail;
      row.addEventListener("click", () => {
        close?.();
        closed();
        item.run(button);
      });
      menu.appendChild(row);
    }
    close = openPopover(menu, button.getBoundingClientRect(), closed, button);
    button.setAttribute("aria-expanded", "true");
  });

  return button;
}
