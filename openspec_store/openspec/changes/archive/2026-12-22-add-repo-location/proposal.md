# Proposal

## Why

A store id says where a repo's specs are, not where its code is. Tools that work on the code (the openspec-ui Console) need that mapping, and `register` is the moment it is known.

## What Changes

- `openspec-store register` accepts a local folder or a repo URL. A URL is cloned under `OPENSPEC_UI_WORKTREE_DIR` (default `~/openspec/worktree/`) and the clone is registered.
- The code location of each store is recorded on this machine.
- Registering an already registered repo records its location instead of failing.
- A command lists stores with their code locations, as text or JSON.

**Out of scope:** committing local paths to the shared registry; pulling or updating clones; moving or deleting code folders; finding repos by scanning the disk.

## Capabilities

### New Capabilities
- `repo-locations`: which local folder holds each store's code.

### Modified Capabilities

## Impact

- `register.py`, `cli.py`, README, `.gitignore` of the checkout. Needed by change `add-agent-console` in the `ui` store.
