# Proposal

## Why

Nothing caps how many agents run at once, two repo entries can put two agents in one folder, and a second browser tab goes stale, even about whether Accept All is on. See explore.md.

## What Changes

- At most 3 turns run at once across repos (`OPENSPEC_UI_MAX_TURNS`); another is refused, naming the busy repos.
- A turn is refused while another runs in the same code folder, or one inside the other.
- Every open tab shows within a few seconds a turn, permission request, Accept All or new conversation started elsewhere.
- While a turn runs, a tab fetches only what is new.

Out of scope: limiting tabs or page requests; queueing turns; seeing or stopping terminal sessions; coordinating commits to `graph-store`; concurrent roadmap writes; reading the subscription's usage; a control for the cap on a Settings page (that is in `add-settings-page`).

Checkpoints touched: none. Permission requests and questions wait for the user as before.

## Capabilities

### New Capabilities

None.

### Modified Capabilities
- `agent-runner`: limits on running turns.
- `agent-console`: open tabs stay current.

## Impact

`openspec-ui`: the chat service, its settings, the chat panel and client, tests and README. No database or dependency change. Follows `retire-gated-workflow`, which edits the same files. Independent of `add-settings-page`.
