# Proposal

## Why

Setting up a store and registering repos needs the command line, and a new user has no store to register into. With both on the Settings page, someone can install the Console and start working. `explore.md` has the background.

## What Changes

- **Store setup on the Settings page:** create a private store, `my-store` unless named otherwise, or connect one that exists, as a folder or git URL. It applies without restarting the engine.
- **Backup:** each store shows whether it is backed up. The user pastes the URL of a GitHub repo they created and pushes with a click. A repo that is public, or whose visibility is unknown, needs a second confirmation.
- **Repo registration:** give a folder or git URL and a store, see what would happen, then register.
- **Optional extras, never preselected:** clone `openspec-store` and pick which of its stores to show as examples; clone the Console's source.
- **The Settings page is split into three sections,** linked in the left sidebar and shown one at a time: *In force* (what is configured now), *Agent* (provider, model, coding agent) and *Store & Repo* (store setup and repo registration).
- With no store yet, the board and the Console point to the Settings page.
- The setup part of the page is a fragment and updates by itself while a job runs.

**Points where the developer must answer:** none added, changed or removed for the agent. The setup forms ask for a confirmation before registering, and before pushing to a repo that is not known to be private; no workflow step waits for them.

**Out of scope:** creating the GitHub repo, signing in to git, unregistering repos, removing a store from the list, pulling, publishing a store, and editing the store command on the page.

## Capabilities

### New Capabilities

- `console-setup`: setting up stores and registering repos from the Console.

### Modified Capabilities

- `app-settings`: the page has three sections; it may take folders and git URLs for setup only, and shows checkouts added on it.
- `roadmap-api`: checkouts also come from the settings file, without a restart.

## Impact

- **Code:** a new `setup.py` and routes under `/setup`; `app_settings.py`, `roadmap.py`, `chat.py` (is a turn running in this folder); a new `ui/setup_panel.py`, and hints on two pages. No database change.
- **Dependency:** `openspec-store` 0.2.0, for `setup`, `connect` and `backup` (change `add-checkout-setup` in the `openspec-store` store).
- **Existing users:** checkouts in `OPENSPEC_UI_STORE_DIR` stay in force; those added on the page come after them.
