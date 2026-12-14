// Settings → Archive page entry.

import { applyTheme } from "../../user/theme.js";
import { mountArchive } from "./archive.js";

applyTheme();

const host = document.getElementById("archive");
if (host) {
  void mountArchive(host);
}
