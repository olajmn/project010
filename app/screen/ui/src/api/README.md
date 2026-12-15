# API calls

Every call the UI makes to the server: each sends a request and returns the answer in the shapes `dataShapes.ts` gives.

## What belongs here

- One file for each route file in `app/doors/browser/routes/`, named the same in camelCase: `accounts.ts`, `changes.ts`, `chat.ts`, `record.ts`, `savedTrees.ts`, `setting.ts`, `tree.ts`.
- `request.ts`: what every call goes through: the fetch, the server's error reason read from a failed answer, and, in the demo, the way to the login page when a session has ended.

What it needs: the server's routes (`app/doors/browser/`). What it gives: one function per call, to the areas.

## Rules

- Only this folder calls the server.
- It imports nothing outside itself but `dataShapes.ts`.
- It has no look, so it has no folder in `css/`.

## In the principle's words

- **Word:** a portico
- **Relative to:** `app/screen/ui/`, where it is a six
- **Test:** the server reaches the hall only through it (A portico)
- **Held by:** `app/screen/ui/`
- **Holds:** its files, as threes
