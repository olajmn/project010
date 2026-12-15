/**
 * `/` menu next to Send — pick a slash-command without typing it.
 */

// Contents
//
// 1. Public API
//    - CommandMenuOpts
//    - installCommandMenu()

import { setTip } from "../../../shell/tip.js";
import { openPopover } from "../../../shared/openPopover.js";
import { CHAT_COMMANDS } from "./catalog.js";

// 1. Public API

type CommandMenuOpts = {
  host: HTMLElement;
  input: HTMLTextAreaElement;
};

export function installCommandMenu(opts: CommandMenuOpts): void {
  const wrap = document.createElement("div");
  wrap.className = "chat-command-menu";

  const toggle = document.createElement("button");
  toggle.type = "button";
  toggle.className = "chat-command-menu-toggle";
  toggle.textContent = "/";
  setTip(toggle, "Show commands");
  toggle.setAttribute("aria-haspopup", "listbox");
  toggle.setAttribute("aria-expanded", "false");

  let close: (() => void) | null = null;
  const closed = (): void => {
    close = null;
    toggle.setAttribute("aria-expanded", "false");
  };

  const pick = (slash: string): void => {
    close?.();
    closed();
    opts.input.value = `${slash} `;
    opts.input.dispatchEvent(new Event("input"));
    opts.input.focus();
    const end = opts.input.value.length;
    opts.input.setSelectionRange(end, end);
  };

  toggle.addEventListener("click", (event) => {
    event.preventDefault();
    if (close) {
      close();
      closed();
      return;
    }
    const panel = document.createElement("div");
    panel.className = "progress-menu chat-command-menu-panel";
    panel.setAttribute("role", "listbox");
    panel.setAttribute("aria-label", "Chat commands");

    for (const cmd of CHAT_COMMANDS) {
      const item = document.createElement("button");
      item.type = "button";
      item.className = "chat-command-menu-item";
      item.setAttribute("role", "option");
      const slash = document.createElement("span");
      slash.className = "chat-command-menu-slash";
      slash.textContent = cmd.slash;
      const blurb = document.createElement("span");
      blurb.className = "chat-command-menu-blurb";
      blurb.textContent = cmd.blurb;
      item.append(slash, blurb);
      item.addEventListener("click", () => pick(cmd.slash));
      panel.appendChild(item);
    }

    close = openPopover(panel, toggle.getBoundingClientRect(), closed, toggle);
    toggle.setAttribute("aria-expanded", "true");
  });

  wrap.append(toggle);
  opts.host.appendChild(wrap);
}
