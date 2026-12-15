// How many levels a map opens with in the public demo (workflow/docs/demo.md), set
// once at startup from GET /api/session. null outside the demo: the map
// then picks a depth that fits the whole tree on screen.

// Contents
//
// 1. Start depth
//    - startDepth
//    - setMapStartDepth()
//    - mapStartDepth()

// 1. Start depth

let startDepth: number | null = null;

export function setMapStartDepth(depth: number | null): void {
  startDepth = depth;
}

export function mapStartDepth(): number | null {
  return startDepth;
}
