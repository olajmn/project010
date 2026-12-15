// The sidebar's "Log out" link (screen/ui/index.html): logs out in the public
// demo (workflow/docs/demo.md); outside it the link is a placeholder that does
// nothing.

// Contents
//
// 1. Log out
//    - wireLogoutLink()

import { logOut } from "../api/setting.js";

// 1. Log out

export function wireLogoutLink(link: HTMLAnchorElement, demo: boolean): void {
  link.addEventListener("click", async (event) => {
    event.preventDefault();
    if (!demo) return;
    await logOut();
    window.location.assign("/demo/login.html");
  });
}
