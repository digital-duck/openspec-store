# Exploration: setting up a store checkout (2026-12-27)

A summary of the discussion that led to this change and to `add-console-setup` in the `ui` store. The aim: someone new can set up a store and register repos from the Console, without the command line.

## What the code says today

| Fact | Where | Why it matters |
|---|---|---|
| `register` needs a checkout: `--store`, or the parent of the registered `openspec-store` folder | `cli.py` | A new user has neither, so the first registration fails |
| No command creates a checkout. `openspec store setup` makes one store, not a folder that holds several | OpenSpec CLI | The files (`store.registry.yaml`, the README table, the ignored `repo.locations.yaml`) are made by hand |
| On a second machine every store folder is registered with a shell loop | README, the Console's runbook | Easy to get wrong |
| `digital-duck/openspec-store` holds the tooling and the author's own public stores | the repo | A clone brings somebody else's specs and a remote the user cannot push to. The tooling itself comes from PyPI |
| Registering an already registered repo with another `--store` records its location in that other checkout, silently | `register`, `only_locate` | A wrong pick in a form would not be noticed |

## Decided with the owner

- A new user gets an empty private store, `my-store` unless they name it otherwise. They create the GitHub repo that backs it up.
- Cloning `openspec-store` is optional, and nothing in it is registered unless picked.

## Options weighed

- **Clone `openspec-store` as the default store.** Rejected: see the fourth row above.
- **Put the logic in the Console.** Rejected: the tooling owns the checkout's layout, and the command line needs the same steps on a server.
- **Create the GitHub repo with `gh`.** Later: it needs a signed-in `gh`, and a pasted URL works with any host.
