# Tasks

## 1. The check
- [x] 1.1 Docker rule in `destructive.py`: `docker [container|network] rm [-f] <names>` is not destructive; `-v`, `volume rm`, `image rm`, `prune`, substitution and globs still are; `docker compose down -v` becomes destructive. Verify: `pytest tests/test_destructive.py` with cases for each.
- [x] 1.2 Leftovers rule: relative paths through a known generated name are not destructive; `..`, `~`, absolute, globs, other names, and any path after `cd`/`pushd` still are. Verify: tests for each, including mixed commands (`rm -rf build ~/x`, `rm -rf build; rm -rf src`).
- [x] 1.3 Existing cases keep their answer. Verify: the current `test_destructive.py` cases pass unchanged.

## 2. Docs
- [x] 2.1 Update the Accept All paragraph of `docs/DEV/console-design.md` and the toggle's help text in `ui/chat_panel.py`. Verify: read against the code; `tests/test_ui_console.py` passes.

## 3. Check
- [x] 3.1 Run the whole suite once. Verify: no new failures.
- [x] 3.2 Developer check with Accept All on: a test run that starts and removes a Docker container and clears `.pytest_cache`, then `rm -rf ~/x` and `docker volume rm x`. Verify: the first two run, the last two wait with a reason.

## Workflow follow-up
- Archive with `openspec archive widen-accept-all-cleanup --store ui -y` after 3.2.
