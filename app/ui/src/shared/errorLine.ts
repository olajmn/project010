// The error line under what failed: "(error: …)" in a <p class="error">.
// Styles: css/shared/chrome.css

// Contents
//
// 1. Error line
//    - errorLine()
//    - showErrorLine()
//    - errorText()

// 1. Error line

/** An error line with `message`; with none, a hidden one to fill later
 *  with showErrorLine(). */
export function errorLine(message?: string): HTMLParagraphElement {
  const line = document.createElement("p");
  line.className = "error";
  if (message === undefined) line.hidden = true;
  else line.textContent = errorText(message);
  return line;
}

/** Shows `line` with `message`. */
export function showErrorLine(line: HTMLElement, message: string): void {
  line.hidden = false;
  line.textContent = errorText(message);
}

function errorText(message: string): string {
  return `(error: ${message})`;
}
