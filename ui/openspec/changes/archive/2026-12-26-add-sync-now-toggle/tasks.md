# Tasks

## 1. Engine
- [x] 1.1 `actions.prompt` and `listed` take `sync_now`; an archive request with it on carries the sync sentence, every other request is unchanged. Verify: tests that the archive text has the sentence only when on, and that the other actions never do.
- [x] 1.2 `chat.py`: `sync_now` on the live conversation and the queue, carried like `accept_all`, off after New conversation and restart; used for a single Archive and for each queued archive; in the view. Verify: tests for a single archive, a batch of three (each request has it), reset on a new conversation, and Accept All unaffected both ways.
- [x] 1.3 `POST /chat/sync-now` in `api.py` and `chat_sync_now` in `ui/client.py`. Verify: an API test and a client test.

## 2. Page
- [x] 2.1 A **Sync Now** toggle next to **Accept All** in `ui/chat_panel.py`, with help text, disabled when no code folder is known or the engine does not send the setting. Verify: an AppTest that toggling calls the engine and that the button hint shows the sentence.
- [x] 2.2 Fit the row: three columns and the CSS in `ui/shared.py`. Verify: developer's look at the sidebar.

## 3. Docs and check
- [x] 3.1 Document the toggle in `docs/DEV/console-design.md` and the README. Verify: read against the code.
- [x] 3.2 Run the whole suite once. Verify: no new failures.
- [x] 3.3 Developer check: archive a batch with Sync Now on and one with it off. Verify: no sync question with it on, the usual one with it off.

## Workflow follow-up
- Archive the change with `openspec archive add-sync-now-toggle --store ui -y` after 3.3.
