# Proposal

## Why

Stores now live in two checkouts on the developer's machine: the private `graph-store` and the public `openspec-store`, because `openspec-store publish` moves the store of a public repo from one to the other. The Console reads the code folders from one checkout's `repo.locations.yaml`, so a repo whose store is in the other checkout is still listed (OpenSpec's registry is machine-wide) but has no code folder, and its chat is off. Measured with the installed tools: read through the private checkout, `zinet` and `notes` show no code folder; read through the public one, `ui` and `qigong` show none.

## What Changes

- `OPENSPEC_UI_STORE_DIR` may name several checkouts, separated by the operating system's path separator (`:` on Linux and macOS, `;` on Windows). One value behaves exactly as today.
- The engine lists repos by running `locations --json --store <dir>` once per checkout and merges the answers by repo id. A repo's code folder is the one recorded in the checkout that holds its store folder; if that checkout is not configured or records none, the first configured checkout that does.
- Each listed repo reports its checkout: the folder that holds its store folder, and that folder's name.
- `GET /roadmap/tool` and the Settings page's "Repo store" block show every configured checkout.
- A configured checkout that is not a folder is refused with a message naming `OPENSPEC_UI_STORE_DIR` and the value; a checkout named twice counts once.

**Not changed:** with the variable unset or holding one checkout, the engine makes the same call as before. Roadmap and document calls, the database, and the keys of conversations, the Chat Log, worktrees and decisions (all the repo id) are untouched: an id points at one store folder on a machine, so the id stays unique across checkouts.

**Out of scope:** the pages (a Store picker is the change `select-store-then-repo`); the default command (`default-to-openspec-store`); any change to the store tool; editing the setting on the Settings page; a different command per checkout.

**Checkpoints touched:** none are added, changed or removed.

## Capabilities

### New Capabilities

None.

### Modified Capabilities
- `roadmap-api`: several checkouts may be configured and are listed together; each repo names its checkout; the tool report lists them.
- `app-settings`: the Settings page shows every checkout in force.

## Impact

- Code: `config.py` (a list of checkouts parsed from the variable), `roadmap.py` (`RoadmapTool` takes the list, runs the command per checkout, merges), `api.py` (`/roadmap/repos`, `/roadmap/tool`, `/settings`), `ui/settings_page.py`, `ui/client.py`.
- Tests: the stub command answers differently per `--store`; new cases for the merge, the fallback, duplicates, and a bad entry in the list; existing single-checkout cases pass unchanged.
- Docs: README (configuration table, "Switching the store command").
- Depends on `switch-to-openspec-store` being archived first, because it changes requirements that change adds.
- No database or schema change. The store tool is not changed.
