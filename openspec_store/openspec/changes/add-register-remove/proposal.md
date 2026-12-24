# Proposal

## Why

`openspec-store register` adds a repo to the store, but nothing takes one out. Retiring a repo today means hand-editing the registry, the README table and the location file, unregistering with OpenSpec and repairing the code repo, with `openspec store remove` one typo away from deleting the specs. The private `graph-store` tool already has this as `register --id <id> --remove` (spec `repo-unregister`, archived change `unregister-repo`, 9 tests); this package forked before that landed and does not have it. `publish` also needs the same archive step and now carries its own copy.

## What Changes

- Add `openspec-store register --id <store-id> --remove`: unregister the store and move its folder to `ARCHIVE/<date>-<id>/` in the checkout. Nothing is deleted and nothing is committed.
- Drop the store from `store.registry.yaml`, the README table and `repo.locations.yaml`, keeping a copy of its registry entry in the archived folder.
- Restore the code repo's `openspec/config.yaml` from the store's config, without the `store:` line. Specs and changes stay in the archive.
- `--dry-run` shows the plan. The `REPO` argument becomes optional; registering still requires it.
- The search page rebuilds its graph when a store is added or removed, not only when a file is newer.
- `publish` uses the same archive and registry-removal code instead of its own copy; its behavior does not change (it still leaves the code repo's `store:` line alone).

Out of scope: a restore command, hard deletion, moving specs and changes back into the code repo, and porting any other private-only difference.

## Capabilities

### New Capabilities
- `repo-unregister`: Retiring a repo's store from the shared checkout without losing its content.

### Modified Capabilities

## Impact

- `src/openspec_store/`: `cli.py`, `register.py`, `build.py`, `locations.py` (a `forget` helper), `publish.py` (shares the archive step).
- `tests/`, both READMEs, `skills/openspec-store/SKILL.md`.
- The checkout gains tracked content under `ARCHIVE/`.
