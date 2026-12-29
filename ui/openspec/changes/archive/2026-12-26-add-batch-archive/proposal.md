# Proposal

## Why

Several changes often become ready to archive together, for example after a batch Apply. Today each one has to be picked and archived by hand, one conversation at a time. Batch Apply already runs a ticked list in sequence, so the same list can archive.

## What Changes

- The Changes list offers a checkbox beside each **ready-to-archive** change as well as each in-progress one. Planned and archived changes still have none.
- With two or more changes ticked, **Archive** archives the ticked ready-to-archive changes one after another, each as its own turn in a new conversation, in list order except that a change runs after the ticked changes it states it must start after.
- A mixed selection is handled by the button clicked: **Apply** acts on the ticked in-progress changes and **Archive** on the ticked ready-to-archive ones. The others are shown as skipped with the reason and add no turn to the log.
- When two or more are ticked and exactly one matches the button, it runs as a queue of one. The button never falls back to the selected change in the right pane while a box is ticked.
- The queue stops at the first failed or stopped turn, as batch Apply does. Progress reads "Archiving 2 of 3", and the "queue will wait for answers" note shows for Archive too.
- Two archives never write the repo's main specs at the same time.

Out of scope: choosing a custom order by hand, resuming a queue after an engine restart, a "Start after" check for Archive, and any change to single Apply or single Archive on the selected change.

No new point where the developer must answer: permission requests and questions wait as in any turn, and Accept All stays off unless the user turns it on.

## Capabilities

### New Capabilities

### Modified Capabilities
- `agent-console`: the batch requirement now covers ready-to-archive changes (checkboxes and which button acts on which ticked changes), and a new requirement describes the Archive queue.

## Impact

- Engine: the queue in `chat.py` takes an action (apply or archive) instead of always applying, and the archive turns hold the main-specs flag; `api.py` and the UI client pass the action.
- UI: `console_page.py` (checkboxes, tick lists per kind) and `chat_panel.py` (Archive button, queue text, note).
- Tests for the queue, API and console page. No database change.
