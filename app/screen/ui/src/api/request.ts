// What every call to the server in src/api/ goes through: the fetch that
// sends a demo visitor whose session ended to the login page, and the
// server's error reason read from a failed answer.

// Contents
//
// 1. Requests
//    - fetch()
//    - httpErrorMessage()

// 1. Requests

/** Every request in src/api/ goes through here. In demo mode a 401
 *  means the session has ended (workflow/docs/demo.md), so the page
 *  goes to the login screen instead of showing an error. */
export function fetch(input: string, init?: RequestInit): Promise<Response> {
  return globalThis.fetch(input, init).then((res) => {
    if (res.status === 401 && !input.startsWith("/api/login")) {
      window.location.assign("/demo/login.html");
    }
    return res;
  });
}

export async function httpErrorMessage(res: Response): Promise<string> {
  const detail = (await res.text()).trim();
  const fromHtml =
    detail.match(/Error code: \d+[\s\S]*?<p>([^<]+)/i)?.[1]?.trim() ??
    detail.match(/<p>([^<]+)<\/p>/i)?.[1]?.trim();
  const plain = (fromHtml || detail || `request failed: ${res.status}`).replace(/\s+/g, " ");
  return plain.slice(0, 240);
}
