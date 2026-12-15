// Height drag on the Current state panel above the chat, and the height it keeps.
//
// Contents
//
// 1. Stored height
//    - HEIGHT_KEY
//    - MIN_PANEL_HEIGHT
//    - MIN_THREAD_HEIGHT
//    - FALLBACK_MAX_HEIGHT
//    - maxPanelHeight()
//    - applyPanelHeight()
//    - storedHeight()
//    - applyStoredPanelHeight()
//
// 2. Drag
//    - installPanelResize()

import { installPointerDrag } from "../../../shell/pointerDrag.js";

// 1. Stored height

// Key kept from the chart this panel replaced, so a pinned height survives.
const HEIGHT_KEY = "projects.chartHeightPx";
const MIN_PANEL_HEIGHT = 0;
const MIN_THREAD_HEIGHT = 80;
const FALLBACK_MAX_HEIGHT = 360;

function maxPanelHeight(panel: HTMLElement): number {
  const chat = panel.closest(".project-chat");
  if (!(chat instanceof HTMLElement)) return FALLBACK_MAX_HEIGHT;
  const thread = chat.querySelector(".chat-thread");
  const panelH = panel.getBoundingClientRect().height;
  const threadH =
    thread instanceof HTMLElement ? thread.getBoundingClientRect().height : 0;
  const steal = Math.max(0, threadH - MIN_THREAD_HEIGHT);
  return Math.max(MIN_PANEL_HEIGHT, Math.floor(panelH + steal));
}

function applyPanelHeight(panel: HTMLElement, px: number): void {
  panel.style.height = `${px}px`;
  panel.style.maxHeight = `${px}px`;
}

/** The pinned height, or NaN when none is stored: then the panel keeps
 *  its CSS height. (A missing key must not read as 0 - Number(null) is 0,
 *  which collapsed the panel.) */
function storedHeight(): number {
  const raw = localStorage.getItem(HEIGHT_KEY);
  if (raw === null || raw.trim() === "") return NaN;
  const h = Number(raw);
  return Number.isFinite(h) && h >= 0 ? h : NaN;
}

export function applyStoredPanelHeight(
  panel: HTMLElement,
  opts?: { clampToContent?: boolean },
): void {
  const h = storedHeight();
  if (!Number.isFinite(h)) return;
  panel.style.height = "";
  panel.style.maxHeight = "";
  const capped = Math.min(maxPanelHeight(panel), h);
  if (opts?.clampToContent === false) {
    // Empty panel (a project with no current state yet): keep the pin so the
    // handle stays usable when switching projects.
    applyPanelHeight(panel, capped);
    return;
  }
  const content = panel.scrollHeight;
  // May be shorter than the content (handle under Current state) but not taller
  // than the content (no empty space under the last line).
  applyPanelHeight(panel, Math.min(capped, content));
}

// 2. Drag

export function installPanelResize(
  panel: HTMLElement,
  handle: HTMLElement,
): void {
  let startY = 0;
  let startH = 0;
  let maxH = FALLBACK_MAX_HEIGHT;

  installPointerDrag(handle, {
    bodyClass: "is-resizing-current-state",
    onStart: (event) => {
      event.stopPropagation();
      startY = event.clientY;
      startH = panel.getBoundingClientRect().height;
      maxH = maxPanelHeight(panel);
    },
    onMove: (event) => {
      const nextH = Math.min(
        maxH,
        Math.max(
          MIN_PANEL_HEIGHT,
          Math.round(startH + (event.clientY - startY)),
        ),
      );
      applyPanelHeight(panel, nextH);
    },
    onEnd: () => {
      try {
        localStorage.setItem(
          HEIGHT_KEY,
          String(Math.round(panel.getBoundingClientRect().height)),
        );
      } catch {
        /* private mode / quota — pin is best-effort */
      }
    },
  });
}
