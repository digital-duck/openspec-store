# Proposal

## Why

Apply on several ticked changes runs them in list order, which is alphanumeric. A change that must follow another can come first: `add-settings-page` ran before `limit-parallel-turns`, declined to start, and the queue still counted it as done. The order is already written in each change's `tasks.md` ("Start after ... is done."), but the queue does not read it.

## What Changes

- The queue reads the "Start after" line of each ticked change's `tasks.md`.
- Ticked changes run with every prerequisite before the changes that need it; otherwise they keep list order.
- A change whose prerequisite is not done when its turn comes is skipped, with the reason shown. The queue goes on.
- A prerequisite is done when it is archived or all its tasks are ticked.
- Changes that wait for each other are skipped, with the reason shown.

## Capabilities

### New Capabilities

### Modified Capabilities
- `agent-console`: the order of a batch Apply, and skipping a change whose prerequisite is not done.

## Impact

- Engine: the batch queue in `chat.py`, plus reading one line of `tasks.md`.
- Console page: the queue line shows skipped changes and why.
- Out of scope: ordering or blocking a single Apply; a new dependency file or field; adding dependencies to `graph-store` or the roadmap; showing dependencies in the Changes list; ticking a missing prerequisite automatically; judging whether a finished turn actually completed its change.
- Gates: adds no point where the developer must answer.
- Follows `batch-apply-changes`, which adds the queue this changes.
