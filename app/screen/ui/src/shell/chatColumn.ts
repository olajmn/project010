// The chat's column: its width, and its closing to 0 when dragged past its
// minimum (it is reopened by dragging back or from its show / hide button).
// Hard min while open; edge-trigger collapse/expand so one drag can go both ways.

// Contents
//
// 1. Types
//    - ChatColumnOpts
//    - ChatColumnApi
//
// 2. Public API
//    - installChatColumn()
//    - readStoredShare()
//    - roseAcross()
//    - fellAcross()

import { installPointerDrag } from "./pointerDrag.js";

// 1. Types

export type ChatColumnOpts = {
  container: HTMLElement;
  handle: HTMLElement;
  /** The chat, which gets the collapsed class. */
  panel: HTMLElement;
  /** Stores the open width as a share of `shareOf`'s width (0–1), so the
   *  column narrows with the window. */
  widthStorageKey: string;
  shareOf: HTMLElement;
  collapsedStorageKey: string;
  /** Hard floor while open; opens here until a width is stored. */
  minWidth: number;
  /** Writes a width to the page. The open width is capped at the
   *  container's width. */
  applyWidth: (px: number) => void;
  /** Falling across this while open → collapse (~ half of min). */
  snapThreshold: number;
  /** Rising across this while collapsed → open (below the snap
   *  threshold, so a short pull opens it). */
  expandThreshold: number;
  containerCollapsedClass: string;
  panelCollapsedClass: string;
  bodyClass: string;
  /** How pointer X maps to column width. */
  widthFromPointer: (clientX: number, rect: DOMRect) => number;
};

export type ChatColumnApi = {
  collapse: () => void;
  expand: () => void;
  /** Re-apply the stored share within today's limits (after the map
   *  appears, its floor can change). */
  refit: () => void;
};

// 2. Public API

export function installChatColumn(opts: ChatColumnOpts): ChatColumnApi {
  let collapsed = localStorage.getItem(opts.collapsedStorageKey) === "1";
  /** Open width as a share of `shareOf`; null until the first drag. */
  let openShare = readStoredShare(opts);
  /** Prior pointer width this drag — edge-trigger snap/expand. */
  let prevRaw: number | null = null;

  const maxOpen = (): number =>
    Math.max(opts.minWidth, opts.container.clientWidth);

  const clampOpen = (px: number): number =>
    Math.min(maxOpen(), Math.max(opts.minWidth, Math.round(px)));

  /** The stored share in pixels today, within the limits. */
  const openPx = (): number =>
    clampOpen(
      openShare != null ? openShare * opts.shareOf.clientWidth : opts.minWidth,
    );

  const refit = (): void => {
    opts.applyWidth(collapsed ? 0 : openPx());
  };

  const pointerWidth = (event: PointerEvent): number =>
    opts.widthFromPointer(
      event.clientX,
      opts.container.getBoundingClientRect(),
    );

  const syncDom = (): void => {
    opts.container.classList.toggle(opts.containerCollapsedClass, collapsed);
    opts.panel.classList.toggle(opts.panelCollapsedClass, collapsed);
    opts.handle.setAttribute(
      "aria-label",
      collapsed ? "Expand column" : "Resize column",
    );
  };

  /** Persist from the final width. Collapse/expand flip only via
   *  edge-trigger mid-drag. Release must not undo either just because the
   *  pointer still sits on the wrong side of a threshold — once flipped,
   *  that state sticks. */
  const finishDrag = (raw: number | null): void => {
    const final = raw ?? prevRaw;
    prevRaw = null;
    if (final == null) return;

    if (collapsed) {
      opts.applyWidth(0);
      return;
    }
    expand(final);
  };

  const collapse = (): void => {
    collapsed = true;
    localStorage.setItem(opts.collapsedStorageKey, "1");
    opts.applyWidth(0);
    syncDom();
  };

  const expand = (width?: number): void => {
    collapsed = false;
    localStorage.setItem(opts.collapsedStorageKey, "0");
    if (width != null) {
      openShare = clampOpen(width) / Math.max(1, opts.shareOf.clientWidth);
      localStorage.setItem(opts.widthStorageKey, openShare.toFixed(4));
    }
    syncDom();
    refit();
  };

  refit();
  syncDom();

  const onMove = (event: PointerEvent): void => {
    const raw = pointerWidth(event);
    const prev = prevRaw;
    prevRaw = raw;

    if (collapsed) {
      if (roseAcross(prev, raw, opts.expandThreshold) ||
          roseAcross(prev, raw, opts.snapThreshold)) {
        expand(raw);
        return;
      }
      opts.applyWidth(0);
      return;
    }

    if (fellAcross(prev, raw, opts.snapThreshold)) {
      collapse();
      return;
    }
    opts.applyWidth(clampOpen(raw));
  };

  installPointerDrag(opts.handle, {
    bodyClass: opts.bodyClass,
    onStart: (event) => {
      prevRaw = pointerWidth(event);
    },
    onMove,
    onEnd: (event) => finishDrag(event ? pointerWidth(event) : null),
  });

  // The window, and the sidebar beside it, both change the container.
  new ResizeObserver(refit).observe(opts.container);

  return { collapse, expand, refit };
}

function readStoredShare(opts: ChatColumnOpts): number | null {
  const stored = Number(localStorage.getItem(opts.widthStorageKey));
  return Number.isFinite(stored) && stored > 0 && stored < 1 ? stored : null;
}

/** Pointer rose across `threshold` (prev below, now at/above). */
function roseAcross(
  prev: number | null,
  raw: number,
  threshold: number,
): boolean {
  return prev != null && prev < threshold && raw >= threshold;
}

/** Pointer fell across `threshold` (prev at/above, now below). */
function fellAcross(
  prev: number | null,
  raw: number,
  threshold: number,
): boolean {
  return prev != null && prev >= threshold && raw < threshold;
}
