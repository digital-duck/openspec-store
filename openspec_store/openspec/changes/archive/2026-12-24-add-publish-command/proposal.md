# Proposal

## Why

The public `openspec-store` is meant to hold the stores of public code repos, and the private `graph-store` checkout holds the rest. Today a store gets from one to the other by hand: copy a folder, re-register the id, edit the registry, and hope nothing private is inside. The four demo stores in the public repo show the cost: `zinet` and `graflang` are identical to the private copies, while `app-graph` and `work-graph` are stale snapshots the private side has since moved past. Doing this by hand also means auditing a store for secrets, home paths, personal emails and references to private repos each time.

## What Changes

- Add `openspec-store publish <id>`: **move** a store from one checkout (default: the one registered for `<id>`) to another (default: the checkout holding the `openspec-store` tooling store, or `--to`). The store's id stays the same, so the code repo's `store:` line needs no edit.
- The command refuses to publish unless the code repo is public and an audit of the store's files (including `decisions.yaml`) finds nothing; `--check` runs only the gates, `--dry-run` shows the whole plan, `--force` overrides the gates.
- The target gets the store as one fresh commit (no history carried over). The source copy moves to `ARCHIVE/<date>-<id>/`, like `register --remove`. Neither checkout is pushed.
- The recorded code folder (`repo.locations.yaml`, per checkout and git-ignored) follows the store, and the machine's registration is re-pointed.
- **BREAKING**: remove the four demo stores (`zinet`, `app-graph`, `graflang`, `work-graph`) from this repo, with their registry rows and README table entries. Their content lives on in the private checkout and can be published again with the new command.

## Capabilities

### New Capabilities
- `store-publish`: moving a store between checkouts, the gates that must pass first, and what each checkout looks like afterwards.

### Modified Capabilities

## Impact

- Code: a new `publish` module and CLI command in `src/openspec_store/`; reuses `register`, `registry` and `locations`.
- Files: `zinet/`, `app-graph/`, `graflang/`, `work-graph/` and their registry rows leave this repo; README text that describes them as a worked example changes.
- Tests: new tests with temporary checkouts and a fake `gh`; tests that use the demo stores as fixtures need their own.
- Out of scope: the multi-store UI (a separate change in the `ui` store), and the actual publishing of any store (done by running the command after this change lands).
