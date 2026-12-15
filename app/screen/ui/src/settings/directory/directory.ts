// Directory — Settings → Directory: accounts with their projects;
// create, rename, and delete (to the archive) accounts, and send a
// project to another account. One row per account and per project
// (../rows.ts).

// Contents
//
// 1. Helpers
//    - editableName()
//    - textInput()
//
// 2. Rows
//    - newAccountSection()
//    - childProjectRow()
//    - accountRows()
//
// 3. mountDirectory()
//    - mountDirectory()

import {
  archiveAccount,
  createAccount,
  fetchAccounts,
  renameAccount,
} from "../../api/accounts.js";
import { fetchProjects } from "../../api/record.js";
import { askToConfirm } from "../../shared/confirmPopover.js";
import { projectsChronologicalForUser } from "../../shared/projectOrder.js";
import { setButtonBusy } from "../../shell/busyButton.js";
import {
  getActiveUserId,
  syncActiveAccount,
  userLabel,
} from "../../user/activeAccount.js";
import type { AccountView, ProjectView } from "../../dataShapes.js";
import { errorLine, showErrorLine } from "../../shared/errorLine.js";
import { runBusy, type Page } from "../busyAction.js";
import { detailsAction } from "../details/details.js";
import { sendAction } from "../sendTo.js";
import {
  settingsAction,
  settingsGroup,
  settingsHint,
  settingsListRow,
  settingsRow,
  settingsSection,
} from "../rows.js";
import { madeAndChanged, shortDate } from "../formatting.js";

// 1. Helpers

/** The name to prefill when renaming; blank for a default-named account. */
function editableName(user: AccountView): string {
  const t = user.text?.trim();
  if (t && t !== "user") return t;
  return "";
}

function textInput(placeholder: string): HTMLInputElement {
  const input = document.createElement("input");
  input.type = "text";
  input.className = "settings-input";
  input.placeholder = placeholder;
  input.autocomplete = "off";
  return input;
}

// 2. Rows

/** "New account": a name field and Create in one row. */
function newAccountSection(onCreate: (name: string) => Promise<void>): HTMLElement {
  const input = textInput("Optional — blank shows its id");
  const create = settingsAction("Create", (btn) => void submit(btn));
  const submit = async (btn: HTMLButtonElement): Promise<void> => {
    setButtonBusy(btn, true);
    try {
      await onCreate(input.value.trim());
      input.value = "";
    } finally {
      setButtonBusy(btn, false);
    }
  };
  input.addEventListener("keydown", (event) => {
    if (event.key === "Enter") void submit(create);
  });
  return settingsSection("New account", settingsGroup([settingsRow("Name", input, [create])]));
}

/** A project under its account: Send… and Details. */
function childProjectRow(project: ProjectView, accounts: AccountView[], page: Page): HTMLElement {
  const send = sendAction(project, accounts, page);
  const row = settingsListRow(
    project.name,
    madeAndChanged(project.started_at, project.created_at),
    [...(send ? [send] : []), detailsAction("project", project.project_id, "directory")],
  );
  row.classList.add("is-child");
  return row;
}

/** An account's row (its name and date; Rename, Delete, Details), then
 *  its projects under it. Rename swaps the row for an edit row. */
function accountRows(
  user: AccountView,
  projects: ProjectView[],
  accounts: AccountView[],
  activeId: string | null,
  page: Page,
): HTMLElement[] {
  const name = userLabel(user);

  const rename = settingsAction("Rename", () => startRename());
  const remove = settingsAction(
    "Delete",
    async (btn) => {
      const ok = await askToConfirm(
        btn.getBoundingClientRect(),
        `Delete “${name}”? It moves to Archive with its projects; restoring it brings them back.`,
        "Delete",
      );
      if (!ok) return;
      await runBusy(btn, page, async () => {
        await archiveAccount(user.id);
        syncActiveAccount(await fetchAccounts());
      });
    },
    true,
  );

  // Details last, so it lines up with the project rows' Details below.
  const row = settingsListRow(name, shortDate(user.created_at), [
    rename,
    remove,
    detailsAction("account", user.id, "directory"),
  ]);
  row.dataset.accountId = String(user.id);
  if (activeId === user.id) row.classList.add("is-active");

  const startRename = (): void => {
    const input = textInput("Name (blank shows its id)");
    input.value = editableName(user);
    const cancel = (): void => edit.replaceWith(row);
    const save = settingsAction("Save", (btn) => {
      void runBusy(btn, page, () => renameAccount(user.id, input.value));
    });
    const edit = settingsRow(name, input, [save, settingsAction("Cancel", cancel)]);
    input.addEventListener("keydown", (event) => {
      if (event.key === "Enter") save.click();
      if (event.key === "Escape") cancel();
    });
    row.replaceWith(edit);
    input.focus();
    input.select();
  };

  return [row, ...projects.map((p) => childProjectRow(p, accounts, page))];
}

// 3. mountDirectory()

export async function mountDirectory(host: HTMLElement): Promise<void> {
  const lists = document.createElement("div");
  lists.className = "settings-lists";
  const error = errorLine();
  const showError = (message: string): void => showErrorLine(error, message);
  const page: Page = { repaint: () => paint(), showError };

  const paint = async (): Promise<void> => {
    error.hidden = true;
    try {
      const [users, projects] = await Promise.all([fetchAccounts(), fetchProjects()]);
      const active = users.filter((u) => !u.archived);
      const activeId = getActiveUserId();

      lists.replaceChildren();
      if (active.length > 0) {
        // One box per account: the account row heads it, its projects
        // below, so where one account ends is plain.
        const groups = active.map((user) =>
          settingsGroup(
            accountRows(
              user,
              projectsChronologicalForUser(projects, user.id),
              users,
              activeId,
              page,
            ),
          ),
        );
        lists.appendChild(settingsSection("Accounts", ...groups));
      } else {
        lists.appendChild(settingsHint("No accounts yet — create one above."));
      }
    } catch (err) {
      showError((err as Error).message);
    }
  };

  const hint = settingsHint(
    "Accounts are created, renamed, and deleted here; the sidebar only switches between them.",
  );

  host.replaceChildren(
    newAccountSection(async (name) => {
      try {
        await createAccount(name || "user");
        await paint();
      } catch (err) {
        showError((err as Error).message);
      }
    }),
    hint,
    lists,
    error,
  );

  await paint();
}
