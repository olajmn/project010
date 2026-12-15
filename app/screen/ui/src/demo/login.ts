// The demo's login page (screen/ui/demo/login.html): one shared password, then on to
// the app. Only reachable in demo mode (workflow/docs/demo.md).

// Contents
//
// 1. Forgetting the last session
//    - SESSION_KEY_PREFIXES
//    - forgetLastSession()
//
// 2. The form
//    - form
//    - input
//    - button
//    - error

import { logIn } from "../api/setting.js";
import { applyTheme } from "../user/theme.js";

applyTheme();

// 1. Forgetting the last session

// Every demo login gets a fresh copy of the data, so it also starts where
// a first visit does: the browser forgets the last project, each map's
// depth and view, and the Current state panel's height and open state
// (so its Changes list shows). Owners of these keys:
// user/activeAccount.ts (lastProjectId:),
// panes/canvas/zoomAndPan/frameControls.ts (map…), and
// panes/chat/currentState/ (projects.chartHeightPx, projects.statusOpen).
// Theme and column widths are kept.
const SESSION_KEY_PREFIXES = [
  "lastProjectId:",
  "mapGrain:",
  "mapView:",
  "mapViewPinned:",
  "projects.chartHeightPx",
  "projects.statusOpen",
];

function forgetLastSession(): void {
  try {
    const keys = Object.keys(localStorage);
    for (const key of keys) {
      if (SESSION_KEY_PREFIXES.some((prefix) => key.startsWith(prefix))) {
        localStorage.removeItem(key);
      }
    }
  } catch {
    // Storage blocked (private mode on some browsers): nothing to forget.
  }
}

// 2. The form

const form = document.getElementById("login-form") as HTMLFormElement;
const input = document.getElementById("login-password") as HTMLInputElement;
const button = form.querySelector("button") as HTMLButtonElement;
const error = document.getElementById("login-error") as HTMLParagraphElement;

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  error.textContent = "";
  button.disabled = true;
  try {
    await logIn(input.value);
    forgetLastSession();
    window.location.assign("/");
  } catch (err) {
    error.textContent = (err as Error).message;
    input.select();
  } finally {
    button.disabled = false;
  }
});
