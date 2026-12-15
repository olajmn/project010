// Settings → Archive page entry.

// Contents
//
// 1. Page entry
//    - host

import { applyTheme } from "../../user/theme.js";
import { mountArchive } from "./archive.js";

// 1. Page entry

applyTheme();

const host = document.getElementById("archive");
if (host) {
  void mountArchive(host);
}
