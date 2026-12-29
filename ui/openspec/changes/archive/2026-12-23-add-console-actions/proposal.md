# Proposal

## Why

With a chat in the Console (change `add-agent-console`), the workflow steps still have to be typed and decisions are not recorded. This adds both. Removing the old gated workflow is the separate change `retire-gated-workflow`.

## What Changes

- Buttons send the OpenSpec skills: Explore, Design, Apply, Archive.
- A brainstorm can be saved as a change's `explore.md`.
- Request change and Approve are links above each document.
- Decisions live in `openspec/decisions.yaml`: the agent logs one it needs and waits; the user can approve single documents, optionally.
- A **Decisions** view lists what is waiting and what was decided.

**Out of scope:** approving a whole change at once; git buttons; editing documents by hand in the page; verifying results; reports, export and analytics (later change).

**Checkpoints touched:** none are removed here (see `retire-gated-workflow`). Approvals are optional; the only block is a decision the agent itself asks for.

## Capabilities

### New Capabilities

### Modified Capabilities
- `agent-console`: actions, decisions.
- `roadmap-page`: the view is picked from a dropdown.
- `audit-trail`: decisions are kept in `decisions.yaml`, with optional approval.

## Impact

- Engine, API, Streamlit app, README.
- Follows `add-agent-console`, which must be archived first.
