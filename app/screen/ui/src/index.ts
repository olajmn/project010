// The workspace: starts it, and wires its three panes to the data.
// Left (sidebar): account switcher, the active account's projects + create.
// Center: open project map. Close lives in the map's own top bar.
// Right: conversation for that project. Wire: project_id / /api/projects.

// Contents
//
// 1. Shell + state
//    - sidebarBrand
//    - sidebarAccountsHost
//    - projectMain
//    - mainEmpty
//    - projectChat
//    - currentStateToggle
//    - currentStateEl
//    - currentStateResize
//    - chatThread
//    - chatForm
//    - chatInput
//    - chatCommandMenuHost
//    - chatError
//    - appShell
//    - workspace
//    - sidebarResize
//    - chatResize
//    - projects
//    - users
//    - selection
//    - openProject()
//    - selectNode()
//    - selectDay()
//    - selected()
//    - ensureSel()
//    - markChosenFrame()
//    - renderAll()
//
// 2. Install panes
//    - chatPane
//    - sidebarApi
//    - chatColumn
//    - afterAccountSwitch()
//    - accountsPanel
//    - createPanel
//    - mapPane
//
// 3. Data
//    - replaceProject()
//    - load()
//
// 4. Initialization

import { fetchAccounts } from "./api/accounts.js";
import { fetchProjects } from "./api/record.js";
import { fetchSession } from "./api/setting.js";
import { installChatResize, installSidebarResize } from "./shell/columnWidths.js";
import { installAccountsPanel } from "./panes/create/accounts/panel.js";
import { renderAccountsBrand } from "./panes/create/accounts/brandButton.js";
import { installAccountSwitcher } from "./panes/create/accounts/accountSwitcher.js";
import { projectToOpen } from "./panes/create/projectsForAccount.js";
import { installCreatePanel } from "./panes/create/createForm.js";
import { installChatPane } from "./panes/chat/chatPane.js";
import { installCommandMenu } from "./panes/chat/commands/menu.js";
import { installCommandHighlight } from "./panes/chat/commands/highlight.js";
import { installEnterToSend } from "./panes/chat/enterToSend.js";
import { installInputGrow } from "./panes/chat/growInput.js";
import { installChatToggle } from "./panes/chat/chatToggle.js";
import { installSendMessage } from "./panes/chat/sendMessage.js";
import { installMapPane } from "./panes/canvas/mapPane.js";
import {
  getActiveUserId,
  getLastProjectId,
  setActiveUserId,
  syncActiveAccount,
} from "./user/activeAccount.js";
import { applyTheme } from "./user/theme.js";
import { toggleMapIds } from "./panes/canvas/idView.js";
import { wireLogoutLink } from "./demo/logoutLink.js";
import { setMapStartDepth } from "./demo/mapStartDepth.js";
import type { AccountView, ProjectView } from "./dataShapes.js";

applyTheme();

// 1. Shell + state

const sidebarBrand = document.getElementById("sidebar-brand") as HTMLButtonElement;
const sidebarAccountsHost = document.getElementById(
  "sidebar-accounts",
) as HTMLElement;
const projectMain = document.getElementById("project-main") as HTMLElement;
const mainEmpty = document.getElementById("main-empty") as HTMLParagraphElement;
const projectChat = document.getElementById("project-chat") as HTMLElement;
const currentStateToggle = document.getElementById("current-state-toggle") as HTMLButtonElement;
const currentStateEl = document.getElementById("current-state-panel") as HTMLElement;
const currentStateResize = document.getElementById("current-state-resize") as HTMLElement;
const chatThread = document.getElementById("chat-thread") as HTMLDivElement;
const chatForm = document.getElementById("chat-form") as HTMLFormElement;
const chatInput = document.getElementById("chat-input") as HTMLTextAreaElement;
const chatCommandMenuHost = document.getElementById(
  "chat-command-menu-host",
) as HTMLElement;
const chatError = document.getElementById("chat-error") as HTMLParagraphElement;
const appShell = document.querySelector(".app-shell") as HTMLElement;
const workspace = document.querySelector(".workspace") as HTMLElement;
const sidebarResize = document.getElementById("sidebar-resize") as HTMLElement;
const chatResize = document.getElementById("chat-resize") as HTMLElement;

let projects: ProjectView[] = [];
let users: AccountView[] = [];
/** The open project, and what is picked in it: a node or a day of changes
 *  (YYYY-MM-DD), never both. Written only by openProject(), selectNode()
 *  and selectDay(). */
const selection: {
  selectedId: string | null;
  selectedNodeId: string | null;
  selectedNodeLabel: string | null;
  selectedDay: string | null;
} = {
  selectedId: null,
  selectedNodeId: null,
  selectedNodeLabel: null,
  selectedDay: null,
};

/** Opens `projectId`, or none, with nothing picked in it. */
function openProject(projectId: string | null): void {
  selection.selectedId = projectId;
  selection.selectedNodeId = null;
  selection.selectedNodeLabel = null;
  selection.selectedDay = null;
}

/** Picks a node, or none; a node lets a picked day go. */
function selectNode(nodeId: string | null, label: string | null): void {
  selection.selectedNodeId = nodeId;
  selection.selectedNodeLabel = label;
  if (nodeId) selection.selectedDay = null;
}

/** Picks a day, or none; a day lets a picked node go. */
function selectDay(day: string | null): void {
  selection.selectedDay = day;
  if (day) {
    selection.selectedNodeId = null;
    selection.selectedNodeLabel = null;
  }
}

function selected(): ProjectView | null {
  return projects.find((p) => p.project_id === selection.selectedId) ?? null;
}

/** Keeps a project of the active account open (projectToOpen()). */
function ensureSel(): void {
  const projectId = projectToOpen(projects, selection.selectedId);
  if (projectId !== selection.selectedId) openProject(projectId);
}

/** Keep the chat's About frame marked as the selection changes. */
function markChosenFrame(): void {
  chatPane.markChosen({
    nodeId: selection.selectedNodeId,
    day: selection.selectedDay,
  });
}

function renderAll(): void {
  accountsPanel.refresh();
  mapPane.render();
  // The map's top bar sets the columns' limits; re-apply them once drawn.
  chatColumn.refit();
  sidebarApi.refit();
}

// 2. Install panes

const chatPane = installChatPane({
  currentStatePanel: currentStateEl,
  currentStateResize,
  currentStateToggle,
  threadEl: chatThread,
  onIsolateChange: () => mapPane.render(),
});

installSendMessage({
  form: chatForm,
  input: chatInput,
  errorEl: chatError,
  getProject: () => selected(),
  getSelectedNodeId: () => selection.selectedNodeId,
  getSelectedNodeLabel: () => selection.selectedNodeLabel,
  getSelectedDay: () => selection.selectedDay,
  getRemovedFocus: () => chatPane.removedFocus(),
  onUpdated: (updated) => replaceProject(updated),
});

installCommandMenu({
  host: chatCommandMenuHost,
  input: chatInput,
});
installCommandHighlight(chatInput);
installInputGrow(chatInput);
installEnterToSend(chatInput, chatForm);

const sidebarApi = installSidebarResize(appShell, sidebarResize, projectChat);
const chatColumn = installChatResize(workspace, chatResize, projectChat);
installChatToggle(workspace, () => {
  if (workspace.classList.contains("is-chat-collapsed")) chatColumn.expand();
  else chatColumn.collapse();
});

/** After the account switcher picks another account. */
function afterAccountSwitch(): void {
  ensureSel();
  if (selected()) createPanel.close();
  chatPane.clearIsolate();
  renderAll();
}

installAccountSwitcher({
  brand: sidebarBrand,
  getUsers: () => users,
  onActiveUserChanged: afterAccountSwitch,
});

const accountsPanel = installAccountsPanel({
  host: sidebarAccountsHost,
  createButton: document.getElementById("create-open") as HTMLElement,
  getUsers: () => users,
  getProjects: () => projects,
  getSelectedId: () => selection.selectedId,
  onSelectProject: (projectId) => {
    const target = projects.find((p) => p.project_id === projectId);
    if (!target) return;
    if (target.account_id != null) {
      setActiveUserId(target.account_id);
    }
    openProject(projectId);
    createPanel.close();
    chatPane.clearIsolate();
    renderAll();
  },
});

const createPanel = installCreatePanel({
  onNeedUser: () => sidebarBrand.click(),
  onChange: () => mapPane.render(),
  onCreated: (created) => {
    projects = [
      created,
      ...projects.filter((p) => p.project_id !== created.project_id),
    ];
    openProject(created.project_id);
    renderAll();
  },
});

const mapPane = installMapPane({
  projectMain,
  mainEmpty,
  projectChat,
  chatInput,
  chatError,
  chatPane,
  getProject: () => selected(),
  isCreateOpen: () => createPanel.isOpen(),
  mountCreate: () => createPanel.mount(projectMain),
  getSelectedNodeId: () => selection.selectedNodeId,
  getSelectedNodeLabel: () => selection.selectedNodeLabel,
  setSelectedNode: (nodeId, label) => {
    selectNode(nodeId, label);
    markChosenFrame();
  },
  getSelectedDay: () => selection.selectedDay,
  setSelectedDay: (day) => {
    selectDay(day);
    markChosenFrame();
  },
  onCloseProject: () => {
    openProject(null);
    chatPane.clearIsolate();
    renderAll();
  },
  onUpdated: (updated) => replaceProject(updated),
  onArchived: (projectId) => {
    projects = projects.filter((p) => p.project_id !== projectId);
    ensureSel();
    renderAll();
  },
  onBrandRender: () =>
    renderAccountsBrand(sidebarBrand, users),
});

// 3. Data

function replaceProject(updated: ProjectView): void {
  projects = projects.map((p) =>
    p.project_id === updated.project_id ? updated : p,
  );
  if (updated.cancelled) {
    projects = projects.filter((p) => p.project_id !== updated.project_id);
    ensureSel();
  } else if (updated.project_id !== selection.selectedId) {
    openProject(updated.project_id);
  }
  if (updated.select) selectNode(updated.select.id, updated.select.label);
  if (updated.toggle_map_ids) toggleMapIds();
  renderAll();
}

async function load(startProjectId: string | null = null): Promise<void> {
  const [loaded, allUsers] = await Promise.all([
    fetchProjects(),
    fetchAccounts(),
  ]);
  projects = loaded;
  users = allUsers;

  syncActiveAccount(users);
  const params = new URLSearchParams(window.location.search);
  const want = params.get("id");
  const wanted = want ? projects.find((p) => p.project_id === want) : undefined;
  if (wanted) {
    if (wanted.account_id != null) {
      setActiveUserId(wanted.account_id);
    }
    openProject(wanted.project_id);
  } else {
    // Demo: a first visit (nothing opened before in this browser) starts
    // on the project the server names.
    const activeId = getActiveUserId();
    if (
      startProjectId !== null
      && activeId !== null
      && getLastProjectId(activeId) === null
    ) {
      openProject(startProjectId);
    }
    ensureSel();
  }
  renderAll();
}

// 4. Initialization

// Demo mode decides the Log out link and how deep maps open, so it is
// known before the first project is drawn.
fetchSession()
  .catch(() => ({ demo: false, map_start_depth: null, start_project_id: null }))
  .then((session) => {
    setMapStartDepth(session.map_start_depth);
    wireLogoutLink(document.getElementById("logout-link") as HTMLAnchorElement, session.demo);
    return load(session.start_project_id);
  })
  .catch((err) => {
    mainEmpty.hidden = false;
    mainEmpty.textContent = `(error: ${(err as Error).message})`;
  });
