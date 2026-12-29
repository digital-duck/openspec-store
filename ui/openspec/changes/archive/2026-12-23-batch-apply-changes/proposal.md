# Proposal

## Why

Applying several in-progress changes means clicking Apply, waiting for the turn, selecting the next change and clicking again, once per change. Someone with a few changes ready cannot start them and walk away.

## What Changes

- The Changes list shows a checkbox beside each in-progress change.
- With two or more ticked, Apply applies them one after another, in list order, instead of only the selected change. With none ticked, Apply works as today.
- The engine owns the queue. Each change runs as its own turn, in a fresh agent conversation, with that change selected.
- The queue stops when a turn fails, is stopped or errors; the Console shows which change it reached and which were not run.
- Stop cancels the running turn and the rest of the queue.
- With Accept All off, the Console warns that the queue will wait at each permission request or question. It still starts.

## Capabilities

### New Capabilities

### Modified Capabilities
- `agent-console`: adds batch Apply of ticked changes, the queue's stop rules, and its progress display.

## Impact

- Engine: a queue per repo on top of the existing one-turn-at-a-time chat; a new API call to start a batch; the chat view reports queue progress.
- Console page: a checkbox column in the Changes list and the batch hint on Apply. No rules move into the page.
- Out of scope: batch Archive, Design or Explore; running changes in parallel; reordering the queue; turning Accept All on automatically; retrying or resuming a stopped queue; ticking changes that are planned, ready to archive or archived.
- Gates: adds no point where the developer must answer. Existing permission prompts and agent questions still wait, and they can stall an unattended queue unless Accept All is on.
