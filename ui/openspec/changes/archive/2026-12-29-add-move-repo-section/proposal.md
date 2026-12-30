## Why

Moving a repo's store from one checkout to another (for example from a private store to the one that is public, or from `my-store` to a team store) needs the command line today: `openspec-store move`. The Settings page already registers repos and creates stores, so a user who set up their stores there has to leave it for the one operation that changes where a repo's specs live.

## What Changes

- The Settings page, in the "Stores and repos" section of Store & Repo, gets a **Move a repo** block under "Register a repo": pick the source store, one of its repos, and the target store; **Preview** shows what `openspec-store move <id> --from <source> --to <target> --dry-run` reports (checks, then every step); **Move** runs it.
- The engine gets two calls beside `/setup/preview` and `/setup/register`: one for the preview and one for the move. The move runs as a background setup job and refuses values that were not previewed, as registration does.
- Only the user's own stores are offered, never the examples checkout. When the target is public, the command's own visibility check and audit apply and the page shows their result. A toggle "Go on although the checks fail (`--force`)", off by default, passes `--force` to the preview and the move; it changes nothing for a private target.
- After a move the page lists the two checkouts to commit and push (nothing is pushed for the user), and the repo list refreshes.
- `openspec-console` needs an `openspec-store` that has `move` (the release after 0.3.0, which has `publish` only); the dependency floor is raised when that release exists.

## Capabilities

### New Capabilities

### Modified Capabilities
- `console-setup`: a repo can be moved between stores from the Settings page.

## Impact

- `src/openspec_ui/setup.py` (`preview_move`, `move`), `api.py` (two routes and a body model), `ui/client.py`, `ui/setup_panel.py` (`_move`), tests (`test_setup*.py`, `test_ui_setup*.py`), `docs/DEV/console-design.md`, `README.md`.
- Depends on change `rename-publish-to-move` in the `openspec-store` store.
