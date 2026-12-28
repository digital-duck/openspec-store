## Why

A schema may give a change three more documents: `security.md`, its security risks, `verify.md`, what a person checks and their verdict, and `review.md`, a review before release. `zinet` does not read them, so tools built on it cannot show them.

## What Changes

- Reading a change returns its `security.md` after its proposal, and its `verify.md` and `review.md` after its tasks, when present.
- A roadmap records them as documents of the change.

## Capabilities

### New Capabilities

### Modified Capabilities

- `openspec-reading`: the documents of a change include security, verify and review.

## Impact

`zinet.openspec.reader`, the roadmap guide and a patch release. The graph.yaml format is unchanged. Out of scope: reading a schema to find further document kinds, and acting on what the documents say.
