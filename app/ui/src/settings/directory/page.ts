// Settings → Directory page entry.
// Mounts the accounts and their projects (directory.ts).

import { applyTheme } from "../../user/theme.js";
import { mountDirectory } from "./directory.js";

applyTheme();

const host = document.getElementById("directory");
if (host) {
  void mountDirectory(host);
}
