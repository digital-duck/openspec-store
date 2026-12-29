## Context

See proposal.md. `ChatService` runs in one process on one event loop and keeps a `_Live` record per repo with a `running` flag, set before anything is awaited. `GET /chat` already takes `after`, but the page always fetches the whole conversation. Only a running turn makes the page refresh itself.

## Goals / Non-Goals

**Goals:** bounded agents, no two in one folder, tabs that agree. **Non-Goals:** locks on files, coordination between engine processes, server push.

## Decisions

- **State: in the engine's memory**, beside `running` (nothing new in git or the database). A restart ends every turn, so nothing needs to survive it.
- **Check and take the slot in one step**, with no `await` between counting, comparing folders and setting `running`, so the event loop makes it atomic. The repo's folder is looked up before that step.
- **Folders compared resolved** (links followed); equal or one containing the other counts as the same, because a subfolder belongs to the same git checkout.
- **`OPENSPEC_UI_MAX_TURNS`**, an environment variable like the other settings; `add-settings-page` offers it on the page and limits it to 1 to 10; until then any whole number from 1 is accepted.
- **Idle pages poll every 5 seconds** and redraw only if a small summary differs: conversation id, last message number, running, waiting requests, Accept All. The view gains `last_seq` so the summary needs no messages. A running turn keeps its 1-second refresh, with the same comparison for the controls outside the transcript.
- **The page keeps the messages it has** per conversation and asks for those after the last; a new conversation id starts over.
- **The rules stay in the engine.** A refusal is the existing busy response with its reason; a React page would poll the same view.

## Risks / Trade-offs

- [A redraw closes an open popover or interrupts typing] -> redraw only on a real change; check in a browser.
- [A forgotten permission prompt holds a slot] -> the refusal says which repo is waiting.
- [Two engines on one database, or a terminal session] -> not covered; stated in the README.
- [Many idle tabs poll] -> each request is small and local.

## Migration Plan

None. Rollback is reverting the commits.
