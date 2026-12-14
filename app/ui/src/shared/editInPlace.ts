// A name edited in place: the element becomes a text field; Enter or leaving the field saves, Escape cancels.
//
// Contents
//  1. Options
//      - EditInPlaceOpts
//  2. Edit
//      - editInPlace()

// 1. Options

export type EditInPlaceOpts = {
  value: string;
  className: string;
  ariaLabel: string;
  /** Called with the trimmed name when it is new and not empty. If it
   *  throws, the element comes back unchanged. */
  onSave: (name: string) => Promise<void>;
};

// 2. Edit

export function editInPlace(el: HTMLElement, opts: EditInPlaceOpts): void {
  const input = document.createElement("input");
  input.type = "text";
  input.className = opts.className;
  input.value = opts.value;
  input.setAttribute("aria-label", opts.ariaLabel);
  el.replaceWith(input);
  input.focus();
  input.select();

  let closed = false;
  const restore = (): void => {
    if (input.parentElement) input.replaceWith(el);
  };
  const finish = (save: boolean): void => {
    if (closed) return;
    closed = true;
    const next = input.value.trim();
    if (!save || !next || next === opts.value.trim()) {
      restore();
      return;
    }
    opts.onSave(next).catch(restore);
  };

  input.addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
      event.preventDefault();
      finish(true);
    } else if (event.key === "Escape") {
      event.preventDefault();
      finish(false);
    }
  });
  input.addEventListener("blur", () => finish(true));
  // Typing or clicking in the field must not reach what holds it.
  input.addEventListener("pointerdown", (event) => event.stopPropagation());
  input.addEventListener("click", (event) => event.stopPropagation());
}
