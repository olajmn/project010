// Settings → Details page entry: one project (?project=<id>) or one
// account (?account=<id>), opened from Directory or Archive (&from=).

// Contents
//
// 1. Page entry
//    - query
//    - host

import { applyTheme } from "../../user/theme.js";
import { mountDetails, setWayBack } from "./details.js";

// 1. Page entry

applyTheme();

const query = new URLSearchParams(location.search);
setWayBack(query.get("from"));
const host = document.getElementById("details");
if (host) {
  void mountDetails(host, query);
}
