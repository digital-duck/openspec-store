# Design

## Context

See proposal.md. The Console page picks a repo from the list the engine returns (`GET /roadmap/repos`), keeps `repo`, `view` and `item` in the URL's query parameters, and calls the engine with the repo id only. After `read-several-checkouts`, each listed repo also reports its `checkout` (path) and `checkout_name`. Repo ids are unique on a machine, so a repo identifies its store.

## Goals / Non-Goals

**Goals:** pick a store, then a repo; old links keep working; the same page and tests can drive a public repo (`zinet`) held by the public checkout.

**Non-Goals:** engine or database changes; naming stores; a store filter elsewhere.

## Decisions

1. **The store is a presentation grouping of the repo list.** The page groups the list by `checkout_name`, which the engine already supplies. Nothing is added to any route. Grouping and link resolution are two small pure functions in `ui/shared.py`, so a React page repeats them in a few lines and the rule is testable without Streamlit.
2. **The repo id stays the identity.** The `store` parameter is a hint for display and for a second dropdown, not a key: a link that names a store that does not hold the repo resolves by the repo and says so, rather than showing nothing. Alternative, treat a mismatch as "not registered", rejected: a stale bookmark after `publish` moves a repo would break, and moving a repo is now routine.
3. **Hidden with one store.** The Store dropdown appears only when the list has two or more checkouts, so a single-checkout setup has no new control and its page tests pass unchanged.
4. **Picking a store selects its first repo** (the list order the engine gives). Remembering the last repo per store was rejected as more state for a convenience.
5. **Labels are the checkout folder's name.** No setting for friendly names; it can come later without changing the URL, which carries that name.
6. **State.** The selection lives in the URL and Streamlit's session state, as today. Nothing is stored in the database or a file.
7. **Regression with `zinet`.** `zinet` is public, small and stable (3 specs, 16 requirements, no active change at the time of writing) and its store was the first published with `openspec-store publish`, so it exercises the path this change exists for. Two layers: an always-on layer with two temporary checkouts and a stub store command (hermetic, in CI-like runs), and an opt-in layer, marked `regression` and enabled by `OPENSPEC_UI_REGRESSION=1`, that uses the real tool and checkouts and asserts lower bounds (at least the 3 specs, a code folder present) so it survives `zinet` growing. It never sends a chat message, so it costs nothing and runs no agent.

## Risks / Trade-offs

- [Two stores with the same folder name] -> Both would read as one label; the Settings page shows the full paths, and grouping uses the path, not the name, so repos are never mixed.
- [A repo moves between stores while a page is open] -> The next reload shows it in its new store; the link still resolves by repo.
- [The opt-in layer is skipped for months and rots] -> It is one command in the README, and it fails with the reason when the tool or the `zinet` store is missing, not silently.

## Migration Plan

1. Land `read-several-checkouts`, then this change.
2. Set `OPENSPEC_UI_STORE_DIR` to both checkouts and restart.
3. Open the Console: pick `openspec-store`, then `zinet`. Run `OPENSPEC_UI_REGRESSION=1 pytest -m regression`.

Rollback: a single checkout hides the Store dropdown; old links keep working either way.
