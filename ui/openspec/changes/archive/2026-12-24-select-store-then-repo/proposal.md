# Proposal

## Why

With stores in two checkouts (private `graph-store`, public `openspec-store`) the Console's repo list mixes both, and the developer has no way to say which set they are working in. A public repo such as `zinet`, small and stable, is also the natural subject for regression-testing the Console, but only if the Console can reach the checkout that holds it and the tests can drive that path.

## What Changes

- The Console sidebar gets a **Store** dropdown above the **Repo** dropdown. The Repo dropdown lists only the picked store's repos. A store is a checkout, shown by its folder name (for example `graph-store`, `openspec-store`).
- With one store the Store dropdown is hidden and the page looks and behaves as today.
- Picking another store selects that store's first repo.
- Links gain an optional `store` parameter (`?store=openspec-store&repo=zinet&view=specs&item=...`). A link without it, including every bookmark made before this change, still works: the repo says which store it is in. If a link names a store that does not hold the repo, the repo wins and the page says so.
- Page texts that name `graph-store` name the configured store tool instead.
- A regression suite uses `zinet`: always-on tests with two temporary checkouts and a stub command, and an opt-in run (`OPENSPEC_UI_REGRESSION=1`) against the real tool and checkouts that lists `zinet` with its code folder, reads its roadmap, specs and documents, and drives the Console to pick store `openspec-store`, then repo `zinet`.

**Not changed:** the engine routes (all take only `repo`), the chat, Chat Log, worktrees and decisions, and the database. Conversations and links keep the repo id as their key.

**Out of scope:** a store filter on the Chat Log; grouping inside the Repo dropdown; friendly names for stores; moving a repo between stores from the page (that is `openspec-store publish`); the engine side (`read-several-checkouts`).

**Checkpoints touched:** none are added, changed or removed.

## Capabilities

### New Capabilities

None.

### Modified Capabilities
- `roadmap-page`: the user picks a store, then a repo; links may name the store.

## Impact

- Code: `ui/console_page.py` (the Store dropdown, the narrowed repo list, the `store` parameter in links and the URL), `ui/shared.py` (grouping repos by store and resolving a link), `ui/client.py` if the repo payload needs a field read.
- Tests: Streamlit app tests with two stub checkouts; a `regression` marker and the opt-in `zinet` run; README section on running it.
- Depends on `read-several-checkouts` (the engine reports each repo's checkout and reads several of them).
- No database, schema or engine route change.
