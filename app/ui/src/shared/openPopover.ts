// Show a small box next to what it is about (every popover: the node ⋯
// menu, + Add, the saved-tree picker, the / menu, the account switcher,
// askToConfirm(), askWhereToSend()), and close it on Escape, a click
// outside, scrolling outside it, or resizing.
//
// Contents
//
// 1. Public API
//    - openPopover()

import { placePopover } from "./placePopover.js";

// 1. Public API

/** Adds `box` to the page under `anchor`. `onDismiss` runs when it is
 *  closed from outside; call the returned function to close it yourself.
 *  Either way it is removed and its listeners with it. A click on
 *  `toggle`, the control that opened it, is left to that control's own
 *  handler, which closes it again. */
export function openPopover(
  box: HTMLElement,
  anchor: DOMRect | null,
  onDismiss: () => void,
  toggle?: HTMLElement,
): () => void {
  const close = () => {
    box.remove();
    document.removeEventListener("click", onOutside, true);
    document.removeEventListener("keydown", onKey);
    document.removeEventListener("wheel", onWheel);
    window.removeEventListener("resize", dismiss);
  };
  const dismiss = () => {
    close();
    onDismiss();
  };
  const outside = (target: EventTarget | null) =>
    !box.contains(target as Node) && !toggle?.contains(target as Node);
  const onOutside = (event: MouseEvent) => {
    if (outside(event.target)) dismiss();
  };
  const onKey = (event: KeyboardEvent) => {
    if (event.key === "Escape") dismiss();
  };
  // Scrolling a long list inside the box must not close it.
  const onWheel = (event: WheelEvent) => {
    if (outside(event.target)) dismiss();
  };

  document.body.appendChild(box);
  placePopover(box, anchor);
  // Next tick: the click that opened this must not also close it.
  setTimeout(() => {
    document.addEventListener("click", onOutside, true);
    document.addEventListener("keydown", onKey);
    document.addEventListener("wheel", onWheel, { passive: true });
    window.addEventListener("resize", dismiss);
  }, 0);
  return close;
}
