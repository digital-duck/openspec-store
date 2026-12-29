## 1. Engine

- [ ] 1.1 Add `preview_move` and `move` to `SetupService`: values (including `force`) checked against the user's own stores and the id pattern, same-store refused, previewed values required, the command run as a job
- [ ] 1.2 Add `MoveIn` and the routes `POST /setup/move/preview` and `POST /setup/move` in `api.py`, and `setup_move_preview` and `setup_move` in `ui/client.py`
- [ ] 1.3 Refuse while a turn runs in the repo's folder; after the move refresh the store listing and return the checkouts to commit, target first

## 2. Settings page

- [ ] 2.1 Add `_move` to `ui/setup_panel.py`: source store, repo, target store, a force toggle (off), Preview; show the command's report; Move only for an unblocked preview
- [ ] 2.2 Show a blocked preview with its findings and no Move button unless the force toggle was on for that preview; after a move name the checkouts to commit and push and say nothing was pushed

## 3. Tests and docs

- [ ] 3.1 Engine tests with the fake `openspec-store` (preview, previewed-values rule incl. force, own stores only, same store, turn running, blocked, success); no real `gh` or checkouts
- [ ] 3.2 Page tests with AppTest for the block (not shown without two stores, preview text, Move hidden when blocked)
- [ ] 3.3 Update `docs/DEV/console-design.md` (setup section) and the README

## 4. Wrap up

- [ ] 4.1 Raise the `openspec-store` floor in `pyproject.toml` once the release with `move` exists
