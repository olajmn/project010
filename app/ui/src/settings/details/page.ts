// Settings → Details page entry: one project (?project=<id>) or one
// account (?account=<id>), opened from Directory or Archive (&from=).

import { applyTheme } from "../../user/theme.js";
import { mountDetails, setWayBack } from "./details.js";

applyTheme();

const query = new URLSearchParams(location.search);
setWayBack(query.get("from"));
const host = document.getElementById("details");
if (host) {
  void mountDetails(host, query);
}
