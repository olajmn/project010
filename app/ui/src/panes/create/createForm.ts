/**
 * Create pane — naming and minting a project. Mirrors
 * backend/project/record/, which owns the same concern server side.
 *
 * The panel renders in the middle column, but it is not the canvas: the
 * column shows Create when there is no canvas to show, or when the
 * sidebar's "+" asks for it over an open project.
 *
 * Empty name is sent as-is; the server picks `New project N`.
 * Add folder mints empty, then walks the same import as the map.
 */

// Contents
//
// 1. Create panel
//    - CreatePanelHandle
//    - CreatePanelOpts
//    - installCreatePanel()

import { createProject } from "../../api/record.js";
import { showErrorLine } from "../../shared/errorLine.js";
import { setButtonBusy } from "../../shell/busyButton.js";
import { setTip } from "../../shell/tip.js";
import { getActiveUserId } from "../../user/activeAccount.js";
import type { ProjectView } from "../../dataShapes.js";
import { mintFromFolder } from "./projectFromFolder.js";

// 1. Create panel

export type CreatePanelHandle = {
  /** True while the panel should take the middle pane. */
  isOpen: () => boolean;
  /** Put the panel in `host` and focus the field. */
  mount: (host: HTMLElement) => void;
  /** Leave the panel — the caller re-renders back to its project. */
  close: () => void;
};

type CreatePanelOpts = {
  /** No live account, so nothing can hold the project. */
  onNeedUser: () => void;
  onCreated: (project: ProjectView) => void;
  /** Re-render the workspace after the panel opens or closes. */
  onChange: () => void;
};

export function installCreatePanel(opts: CreatePanelOpts): CreatePanelHandle {
  const openBtn = document.getElementById("create-open") as HTMLButtonElement;
  // Left edge of the sidebar, and its block clips below: the label goes
  // above and starts at the button.
  setTip(openBtn, "Create project", "below", "start");
  const panel = document.getElementById("create-panel") as HTMLElement;
  const heading = document.getElementById("create-heading") as HTMLParagraphElement;
  const form = document.getElementById("create-form") as HTMLFormElement;
  const input = document.getElementById("create-input") as HTMLTextAreaElement;
  const error = document.getElementById("create-error") as HTMLParagraphElement;
  const submit = document.getElementById("create-bare") as HTMLButtonElement;
  const folderBtn = document.getElementById("create-folder") as HTMLButtonElement;

  let open = false;

  const clearError = (): void => {
    error.hidden = true;
    error.textContent = "";
  };

  /** The active account's id, or null after saying how to make one. */
  const accountOrAsk = (): string | null => {
    const userId = getActiveUserId();
    if (userId === null) {
      error.hidden = false;
      error.textContent =
        "(no account yet: make one in Settings → Directory, under Manage accounts)";
      opts.onNeedUser();
    }
    return userId;
  };

  openBtn.addEventListener("click", () => {
    open = true;
    if (getActiveUserId() !== null) clearError();
    opts.onChange();
  });

  /** An empty project with the typed name. */
  const mint = async (): Promise<void> => {
    const text = input.value.trim();
    const userId = accountOrAsk();
    if (userId === null) return;

    input.disabled = true;
    setButtonBusy(submit, true);
    clearError();
    try {
      const created = await createProject(text, userId);
      input.value = "";
      open = false;
      opts.onCreated(created);
    } catch (err) {
      showErrorLine(error, (err as Error).message);
    } finally {
      input.disabled = false;
      setButtonBusy(submit, false);
    }
  };

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    void mint();
  });

  folderBtn.addEventListener("click", () => {
    void addFolder();
  });

  const addFolder = async (): Promise<void> => {
    const userId = accountOrAsk();
    if (userId === null) return;
    setButtonBusy(folderBtn, true);
    clearError();
    try {
      const created = await mintFromFolder({
        typedName: input.value,
        userId,
      });
      if (!created) return;
      input.value = "";
      open = false;
      opts.onCreated(created);
    } catch (err) {
      showErrorLine(error, (err as Error).message);
    } finally {
      setButtonBusy(folderBtn, false);
    }
  };

  return {
    isOpen: () => open,

    mount: (host: HTMLElement) => {
      host.appendChild(panel);
      panel.hidden = false;
      heading.textContent =
        getActiveUserId() === null
          ? "Make an account in Settings → Directory, then name a project."
          : "Name a new project.";
      // Drop a stale "no account" error once an account is active.
      if (getActiveUserId() !== null) clearError();
      input.focus();
    },

    close: () => {
      open = false;
    },
  };
}
