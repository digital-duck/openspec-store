# Proposal

## Why

Archiving a change asks the developer whether to sync its specs into the main specs: "Sync now (Recommended)", "Archive without syncing" or "Cancel". Accept All does not answer it, because agent questions always wait. When a developer archives a ticked batch, the same question comes back for every change, and the answer is almost always the recommended one.

## What Changes

- A new toggle **Sync Now** sits next to **Accept All**. Accept All keeps answering permission requests in every turn, Apply and Archive alike; Sync Now answers only the archive's sync question. The two are independent, so a hands-off archive batch uses both. While it is on, an Archive (a single change, or each change of a ticked batch) tells the agent to sync the change's specs now, instead of asking. The Console adds that instruction to the archive request it sends.
- The toggle works like Accept All: it belongs to the conversation it is turned on in, it is carried from one change of a running queue to the next, and it is off again after New conversation or an engine restart. Only the user turns it on.
- It decides only the sync question. When specs cannot be synced (the delta is blocked), or any other question comes up, the question still waits for the developer. Accept All is not changed and is not implied by Sync Now, and the other way round.
- The button hint (the text of the request that will be sent) shows the added instruction, so the developer sees what Archive will say.

**Not changed:** Accept All and how it treats permission requests and questions; the other buttons; the archive skill itself; the database schema.

**Out of scope:** answering other agent questions automatically; remembering the toggle across restarts or as a Settings entry; changing the wording of the archive skill's question.

**Developer decision points:** removes one: the sync question of an archive, while the toggle is on. Permission requests and all other questions are unchanged.

## Capabilities

### New Capabilities

None.

### Modified Capabilities
- `agent-console`: a Sync Now toggle that answers the archive's sync question ahead of time, for one change or a batch.

## Impact

- Code: `actions.py` (the archive request), `chat.py` (the setting, carried by the queue), `api.py` (one endpoint), `ui/client.py` and `ui/chat_panel.py` (the toggle). No migration.
- Tests: `test_batch.py` or a new test file, `test_ui_console.py`.
- Docs: the Console section of `docs/DEV/console-design.md`, README "Good to know".
