// Settings → Directory page entry.
// Mounts the accounts and their projects (directory.ts).

// Contents
//
// 1. Page entry
//    - host

import { applyTheme } from "../../user/theme.js";
import { mountDirectory } from "./directory.js";

// 1. Page entry

applyTheme();

const host = document.getElementById("directory");
if (host) {
  void mountDirectory(host);
}
