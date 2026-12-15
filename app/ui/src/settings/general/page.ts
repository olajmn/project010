// Settings → General page entry.
// Appearance (theme) and which model answers the chat.

// Contents
//
// 1. Page entry
//    - appearance
//    - host

import { applyTheme } from "../../user/theme.js";
import { mountAppearance } from "./appearance.js";
import { mountModelFacts } from "./modelFacts.js";

// 1. Page entry

applyTheme();

const appearance = document.getElementById("appearance");
if (appearance) mountAppearance(appearance);

const host = document.getElementById("model-facts");
if (host) {
  void mountModelFacts(host);
}
