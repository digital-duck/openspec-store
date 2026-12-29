# Proposal

## Why

Accept All answers permission requests but waits for anything that looks destructive. Today the only cleanup it lets through is `rm`/`rmdir` of a scratch folder (`/tmp`, `$TMPDIR`, a `mktemp` variable). Ordinary test runs also clean up after themselves in two more ways: they remove Docker containers and networks they started (`docker rm -f test-db`), and they delete generated leftovers in the working folder (`.pytest_cache`, `__pycache__`, `build`). Each of these stops an unattended run to ask, and the developer answers yes every time. The goal is to let these routine cleanups through while anything that could reach outside the working folder keeps asking.

## What Changes

- **Docker:** `docker rm`, `docker container rm` and `docker network rm`, with `-f` only and with each target a plain name or id, no longer wait under Accept All. Still waiting: `-v`/`--volumes`, `docker volume rm`, `docker image rm`, any `prune`, a target made by substitution or a glob (such as `$(docker ps -aq)`), and `docker compose down -v`, which removes volumes and is now treated as destructive.
- **Working folder:** `rm`/`rmdir` whose every target is a relative path that goes through a known generated name (`.pytest_cache`, `__pycache__`, `.mypy_cache`, `.ruff_cache`, `.tox`, `htmlcov`, `.coverage`, a `*.egg-info` folder, `build`, `dist`, `tmp`) no longer waits. No `..`, `~`, absolute path or other glob.
- **Outside the working folder:** unchanged and now written down. An `rm` of anything outside the working folder and outside the scratch folders waits, and so does a relative `rm` that comes after a `cd` or `pushd` in the same command, because the folder it points to is no longer the working folder.
- The existing scratch-folder rule is recorded in the spec (it was only in code and docs).
- Docs: the Accept All paragraph of `docs/DEV/console-design.md`, and the help text of the toggle.

**Not changed:** `git rm`, `git clean` and other git commands; `sudo`; SQL and library deletes; `docker exec ... rm` (it can reach a bind-mounted host folder); questions, which always wait; Accept All itself, which stays off by default.

**Out of scope:** a setting to edit the allowed names; judging a script or program the agent runs (the check reads the text of a command and can still miss things, as before); knowing the actual working folder in the check.

**Developer decision points:** removes some: those permission requests for the cleanups above while Accept All is on. Questions are unchanged.

## Capabilities

### New Capabilities

None.

### Modified Capabilities
- `agent-runner`: what Accept All still holds back as destructive.

## Impact

- Code: `src/openspec_ui/destructive.py`. Tests: `tests/test_destructive.py`.
- Docs: `docs/DEV/console-design.md`, help text in `ui/chat_panel.py`.
