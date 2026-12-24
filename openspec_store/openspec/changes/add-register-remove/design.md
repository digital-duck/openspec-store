# Design

## Context

See proposal.md for why. `register` writes a store folder, an OpenSpec registration, a registry entry, the README table and a location line, and replaces the repo's config with a pointer. The private tool's `--remove` reverses that and is specified and tested there (`repo-unregister`); this change brings it here and lets `publish` share its archive step. The search graph is stale only when a `.md` file is newer than it (`build.is_stale`), which a removal never causes.

## Goals / Non-Goals

**Goals:** reverse the registration with no data loss; leave a consistent state if a step fails; one archive routine for both `--remove` and `publish`.

**Non-Goals:** restoring from the archive (by hand: move the folder back, then `register`); cleaning up other machines; changing what `publish` does.

## Decisions

- **A flag on `register`**, as in the private tool, rather than a new command. `REPO` becomes optional and the combinations are checked in the command.
- **`openspec store unregister`, never `store remove`**, which deletes the folder.
- **Check everything, then act.** Load the registry and locations, check the folder, registration and archive target, and read the store config before the first write.
- **Order: unregister, move, registry and README, locations, repo config.** Unregistering first means OpenSpec never points at a missing folder; if the move fails, register the folder again. The repo config comes last because it is outside the checkout and may fail on its own.
- **Plain directory rename, not `git mv`**, so untracked files come along. Git detects the renames when both paths are staged.
- **Folder name comes from the registry entry's `folder`**, falling back to the id; the entry is saved as `ARCHIVE/<date>-<id>/registry-entry.yaml` without a location.
- **Search staleness compares the store list.** The names of the built store roots are saved beside `graph.json`; a different or missing list makes the graph stale. Chosen over deleting the cache during removal, which would miss removals that arrive by `git pull`.
- **Shared archive step.** The move to `ARCHIVE/`, the saved registry entry, the registry and README update and the `locations.forget` call become functions that `--remove` and `publish` both call. `publish` passes extra entry fields (`published_to`, `published_on`) and does not touch the code repo's config; `--remove` does. Alternative: leave `publish`'s own copy, which would be two archive routines to keep equal.
- **`locations.forget`** is added to `locations.py` (the private tool has it; `publish` has a private helper for the same thing, which goes away).

`ARCHIVE/` has no `openspec/` folder, so `build.store_roots` already skips the stores inside it.

## Risks / Trade-offs

- [Other clones of the code repo keep the pointer] → Only the recorded one is restored; the output says to commit it.
- [Other machines keep the registration after pulling] → Document `openspec store unregister <id>`.
- [The restored repo has no specs or changes] → Say so in the output and name the archive folder.
- [A step after the move fails] → Report what was done and what remains; nothing is lost.
- [Sharing the routine could change `publish`] → Its 59-plus tests stay and must pass unchanged.
