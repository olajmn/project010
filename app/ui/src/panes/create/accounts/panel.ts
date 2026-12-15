// The sidebar's project area: the active account's projects
// (projectList.ts), always shown under the account switcher
// (accountSwitcher.ts), with "+" under them. Accounts are made and
// changed in Settings → Directory.

// Contents
//
// 1. Types
//    - AccountsPanelOptions
//    - AccountsPanelApi
//
// 2. Public API
//    - installAccountsPanel()

import { syncActiveAccount } from "../../../user/activeAccount.js";
import type { AccountView, ProjectView } from "../../../dataShapes.js";
import { buildProjectList } from "./projectList.js";

// 1. Types

export type AccountsPanelOptions = {
  host: HTMLElement;
  /** The "+" button; the list sits right above it. */
  createButton: HTMLElement;
  getUsers: () => AccountView[];
  getProjects: () => ProjectView[];
  getSelectedId: () => string | null;
  onSelectProject: (projectId: string) => void;
};

export type AccountsPanelApi = {
  /** Redraw from the current accounts and projects. */
  refresh: () => void;
};

// 2. Public API

export function installAccountsPanel(
  opts: AccountsPanelOptions,
): AccountsPanelApi {
  const panel = document.createElement("div");
  panel.className = "sidebar-accounts-panel";
  panel.setAttribute("role", "region");
  panel.setAttribute("aria-label", "Projects");
  opts.host.insertBefore(panel, opts.createButton);

  const rebuild = (): void => {
    panel.innerHTML = "";
    // Null only when there is no live account.
    const activeId = syncActiveAccount(opts.getUsers());

    if (activeId === null) {
      const empty = document.createElement("p");
      empty.className = "sidebar-empty";
      empty.textContent = "No accounts yet — create one in Settings → Directory.";
      panel.appendChild(empty);
      return;
    }

    panel.appendChild(
      buildProjectList(
        activeId,
        opts.getProjects(),
        opts.getSelectedId(),
        opts.onSelectProject,
      ),
    );
  };

  return { refresh: rebuild };
}
