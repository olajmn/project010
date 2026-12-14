// A drag on a handle with the pointer: capture, one pointer at a time, and every way a drag can end.
//
// Contents
//  1. Options
//      - PointerDragOpts
//  2. Drag
//      - installPointerDrag()

// 1. Options

export type PointerDragOpts = {
  /** On `document.body` while the drag lasts. */
  bodyClass: string;
  onStart?: (event: PointerEvent) => void;
  onMove: (event: PointerEvent) => void;
  /** The release, or null when the drag ended without one (the window
   *  lost focus, or the capture was dropped). Called once per drag. */
  onEnd: (event: PointerEvent | null) => void;
};

// 2. Drag

export function installPointerDrag(
  handle: HTMLElement,
  opts: PointerDragOpts,
): void {
  let dragging = false;
  let activePointerId: number | null = null;

  const isOther = (event: PointerEvent): boolean =>
    activePointerId != null && event.pointerId !== activePointerId;

  const end = (event: PointerEvent | null): void => {
    if (!dragging) return;
    dragging = false;
    document.body.classList.remove(opts.bodyClass);
    window.removeEventListener("pointerup", onUp);
    window.removeEventListener("pointercancel", onUp);
    window.removeEventListener("blur", onBlur);
    if (activePointerId != null) {
      try {
        handle.releasePointerCapture(activePointerId);
      } catch {
        /* already released */
      }
      activePointerId = null;
    }
    opts.onEnd(event);
  };

  const onUp = (event: PointerEvent): void => {
    if (!isOther(event)) end(event);
  };

  const onBlur = (): void => end(null);

  handle.addEventListener("pointerdown", (event) => {
    if (event.button !== 0) return;
    event.preventDefault();
    dragging = true;
    activePointerId = event.pointerId;
    handle.setPointerCapture(event.pointerId);
    document.body.classList.add(opts.bodyClass);
    window.addEventListener("pointerup", onUp);
    window.addEventListener("pointercancel", onUp);
    window.addEventListener("blur", onBlur);
    opts.onStart?.(event);
  });
  handle.addEventListener("pointermove", (event) => {
    if (dragging && !isOther(event)) opts.onMove(event);
  });
  handle.addEventListener("pointerup", onUp);
  handle.addEventListener("pointercancel", onUp);
  handle.addEventListener("lostpointercapture", (event) => {
    // Capture dropped without a clean pointerup (tab switch, OS gesture, …).
    if (!isOther(event)) end(null);
  });
}
