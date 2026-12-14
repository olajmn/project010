// A row action's work on a Settings page: the button busy while it runs,
// then the page repainted, or the button back and the error shown.

// Contents
//  1. Busy action
//      - Page
//      - runBusy()

import { setButtonBusy } from "../shell/busyButton.js";

// 1. Busy action

/** What a row's actions need from their page: repaint after a change,
 *  and a place to show a failure. */
export type Page = {
  repaint: () => Promise<void>;
  showError: (message: string) => void;
};

/** Runs `work` with `button` busy, then repaints `page`; on failure the
 *  button comes back and the error shows. */
export async function runBusy(
  button: HTMLButtonElement,
  page: Page,
  work: () => Promise<unknown>,
): Promise<void> {
  setButtonBusy(button, true);
  try {
    await work();
    await page.repaint();
  } catch (err) {
    setButtonBusy(button, false);
    page.showError((err as Error).message);
  }
}
