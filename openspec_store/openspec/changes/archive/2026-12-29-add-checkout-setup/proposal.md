# Proposal

## Why

`register` needs a store checkout, and no command makes one, so a new user is stuck at the first step. On a second machine, each store of an existing checkout has to be registered by a shell loop. `explore.md` has the background.

## What Changes

- **`openspec-store setup [FOLDER]`** creates an empty checkout, `~/openspec/my-store` by default: a git repo with the registry, a README with its table, and a `.gitignore` that keeps machine-specific locations out.
- **`openspec-store connect SOURCE`** takes a checkout that exists, as a folder or a git URL to clone, and registers its stores with OpenSpec: all of them, only the named ones, or none.
- **`openspec-store backup --store FOLDER`** says whether a checkout is backed up to its remote. It can set the remote, and commit and push on request. It does not push to a repo that is public, or whose visibility is unknown, unless told to.
- **`register` no longer records a location in the wrong checkout.** For a repo whose store is already registered, the checkout that holds the store is used; naming another one is refused.
- All three new commands have `--json`; the two that create or register have `--dry-run`.

**Out of scope:** creating the GitHub repo, pulling, resolving diverged histories, encrypting a store, and removing a checkout.

## Capabilities

### New Capabilities

- `checkout-setup`: creating a store checkout, connecting an existing one, and backing one up.

### Modified Capabilities

- `repo-locations`: which checkout records the location of a repo that is already registered.

## Impact

- **Code:** a new module `checkout.py`, three commands and one check in `cli.py`. No new dependency; `gh` is optional.
- **Release:** version 0.2.0. The Console's `add-console-setup` needs it.
- **Existing users:** `register <repo> --store OTHER` for an already registered repo now fails where it used to record a location that was easy to miss.
