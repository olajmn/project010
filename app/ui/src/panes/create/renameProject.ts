/**
 * Click the map title to rename the project. The map only paints the
 * label; this file owns the edit, in place (shared/editInPlace.ts). The
 * chat does not call it.
 */

// Contents
//
// 1. Rename
//    - RenameHandler
//    - installTitleRename()

import { editInPlace } from "../../shared/editInPlace.js";

// 1. Rename

type RenameHandler = (name: string) => Promise<void>;

export function installTitleRename(
  nameText: HTMLElement,
  storedName: string,
  onRename: RenameHandler,
): void {
  nameText.classList.add("is-renamable");
  nameText.title = "Rename";
  nameText.tabIndex = 0;

  const start = (event: Event): void => {
    event.preventDefault();
    event.stopPropagation();
    if (nameText.parentElement?.querySelector(".progress-name-input")) {
      return;
    }
    editInPlace(nameText, {
      value: storedName,
      className: "progress-name-input",
      ariaLabel: "Project name",
      onSave: onRename,
    });
  };

  nameText.addEventListener("click", start);
  nameText.addEventListener("keydown", (event) => {
    if (event.key === "Enter" || event.key === " ") {
      start(event);
    }
  });
}
