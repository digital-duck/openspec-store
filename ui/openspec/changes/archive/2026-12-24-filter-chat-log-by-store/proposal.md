# Proposal

## Why

The Console now picks a store and then a repo, but the Chat Log still lists every repo of every store in one Repo filter. With repos in two checkouts (private `graph-store`, public `openspec-store`), the developer cannot narrow the log to one store, and the two pages disagree about how repos are grouped. Checking the Store dropdown by hand also showed it sat between the Repo heading and the Repo picker, which reads as part of Repo, not above it.

## What Changes

- The Chat Log sidebar gets a **Store** filter above Repo: `All` or one store. Picking a store narrows the Repo and Change choices and the list of conversations to that store's repos. With one store, or when the engine cannot list stores, the filter is hidden.
- `GET /log/sessions` accepts an optional `store` (the checkout path); the engine keeps only conversations of repos held by that checkout and reports `repos` and `changes` of those. `total` still counts every conversation, so "nothing recorded yet" stays accurate.
- The Console's Store dropdown moves above the whole Repo control (heading, reload button and picker).

**Not changed:** how conversations are stored or keyed (the repo id), search, the date filter, the Console's behaviour and links.

**Out of scope:** a `store` link parameter on the Chat Log; showing the store in each list row or in the conversation header; remembering the filter between visits.

**Checkpoints touched:** none are added, changed or removed.

## Capabilities

### New Capabilities

None.

### Modified Capabilities
- `chat-log`: the list can be filtered by store.

## Impact

- Code: `api.py` (`store` parameter), `chatlog.py` (a repo-set restriction), `ui/chat_log_page.py` (the filter), `ui/client.py`, `ui/console_page.py` (order of widgets).
- Tests: engine and page cases for one store, two stores and the narrowing of Repo and Change; the Console's order.
- No database or schema change.
