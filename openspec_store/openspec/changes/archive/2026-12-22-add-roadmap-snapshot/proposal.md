# Proposal

## Why

`roadmap.graph.yaml` shows only the present: each run replaces it. A milestone is also a snapshot of the project, and relying on git history to recover earlier roadmaps is not good enough: uncommitted versions are lost and the rest are hard to browse.

## What Changes

- Add `openspec-store roadmap --repo <repo> --snapshot <name>`: besides updating the current roadmap, keep a dated copy in `openspec/roadmaps/`.
- A snapshot is never overwritten.

**Out of scope:** automatic snapshots when a milestone completes; showing or comparing snapshots in any UI (`zinet diff` already compares two files); preserving copies of the referenced `.md` files; committing or pushing.

## Capabilities

### New Capabilities

### Modified Capabilities
- `repo-roadmap`: add keeping dated snapshots.

## Impact

- `cli.py`, `repo.py`, tests, README. No new dependency and no change to zinet or the file format.
- A new `openspec/roadmaps/` folder in stores that use it. OpenSpec ignores it.
