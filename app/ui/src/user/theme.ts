// UI theme preference (light | dark). Wire: html[data-theme] + localStorage.

// Contents
//
// 1. Theme
//    - STORAGE_KEY
//    - Theme
//    - getTheme()
//    - applyTheme()
//    - setTheme()

// 1. Theme

const STORAGE_KEY = "ui.theme";

export type Theme = "light" | "dark";

/** Dark unless the user chose light in Settings. */
export function getTheme(): Theme {
  const raw = localStorage.getItem(STORAGE_KEY);
  return raw === "light" ? "light" : "dark";
}

/** Show `theme`, by default the stored one (call early on each page entry). */
export function applyTheme(theme: Theme = getTheme()): void {
  document.documentElement.setAttribute("data-theme", theme);
}

export function setTheme(theme: Theme): void {
  localStorage.setItem(STORAGE_KEY, theme);
  applyTheme(theme);
}
