# Design

## Context

See proposal.md. `RoadmapTool` runs the store command: `locations --json [--store DIR]` lists every store registered with OpenSpec on the machine, with the code folder recorded in the checkout that was read, and `roadmap --repo X` writes a roadmap (it resolves repos through OpenSpec's registry and needs no checkout). A repo id points at one store folder on a machine (`openspec store register --id X` gives an id one path, and `openspec-store publish` moves a store rather than copying it). Measured: `locations --json --store` against each of the two real checkouts returns the same ids, with a code folder only for the repos whose record is in the checkout that was read.

## Goals / Non-Goals

**Goals:** every repo of every configured checkout shows its code folder; one checkout behaves as today; Streamlit learns each repo's checkout from the engine.

**Non-Goals:** any page change; changing how conversations, the Chat Log, worktrees or decisions are keyed; a new store tool option.

## Decisions

1. **The existing variable takes a list**, split on the operating system's path separator (`os.pathsep`), with blanks dropped, `~` expanded, and the same folder counted once. One value is a list of one, so no migration. Alternative, a second variable (`OPENSPEC_UI_STORE_DIRS`), rejected: two ways to say one thing.
2. **One call per checkout, merged by id in the engine.** For each id, the code folder comes from the checkout that holds the store folder (the parent of the `store` path the command reports), else from the first configured checkout with a record. Merging in the engine keeps Streamlit free of the rule and lets a React page use the same route. The calls run in order and the result is cached for the existing cache time, so a page view still starts no process.
3. **The checkout is derived, not configured per repo.** `checkout` is the parent of the reported store folder and `checkout_name` its name, so a repo held by a checkout that is not configured still reports the right one. No tool change is needed: both `graph-store` and `openspec-store` accept `--store` on `locations` today.
4. **The repo id stays the key everywhere.** The id is unique on a machine, so there is nothing to disambiguate, and a repo keeps its conversations, Chat Log entries, worktrees and decisions when `publish` moves its store. Alternative, a `(store, repo)` key, rejected: a database migration and a wider change for no collision to avoid.
5. **State.** The list is an environment variable read at start, like the other store settings; nothing is stored in the database or the settings file. The checkout of a repo is read from the store tool at request time, not remembered.

## Risks / Trade-offs

- [A store folder copied by hand into a second checkout] -> Only the registered folder is listed; the copy is invisible to the Console, as to OpenSpec.
- [One slow or failing checkout call] -> A failure of any call is reported with the checkout it ran for; nothing partial is shown as if complete.
- [Two calls per refresh instead of one] -> Cached, and the Refresh button is the only thing that bypasses the cache.
- [Path separator confusion on Windows (`C:\...`)] -> The separator is `;` there; the Settings page shows each parsed entry, so a mistake is visible.

## Migration Plan

1. Archive `switch-to-openspec-store`, then this change.
2. Set `OPENSPEC_UI_STORE_DIR=~/openspec/graph-store:~/openspec/openspec-store`; restart the engine.
3. Check the Settings page (both checkouts) and that `zinet` and `ui` both show a code folder.

Rollback: set one checkout (or unset) and restart.
