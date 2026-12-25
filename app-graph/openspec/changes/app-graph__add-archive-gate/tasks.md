# Tasks

## 0. Gate

- [x] 0.1 `app-graph__add-scenario-trace`, `app-graph__add-tasks-graph` and `app-graph__add-tasks-md-render` are done; their tasks are all ticked in the store

## 1. Checks

- [x] 1.1 Write `src/appgraph/gate.py` with a check result type and the patch-landed and blueprint-validates checks; `tests/test_gate.py::TestPatchLanded` and `TestValidates` pass
- [x] 1.2 Add the trace, tasks-complete and plan-in-step checks by calling the trace and tasks code; `TestTrace` and `TestTasks` cover a stale id, an uncovered scenario, an open task and a mismatch
- [x] 1.3 Add the code-to-node check: changed files from `git diff --name-only BASE`, owner by `file:`, `gate_ignore:` globs, test files exempt, a warning when no ownership data; `TestOwnership` runs on a temporary git repo and covers each scenario of the spec

## 2. Command

- [x] 2.1 Add `appgraph gate CHANGE --blueprint DIR --base REF [--repo DIR] [--skip CHECK]` that runs all checks, prints one line each and exits 1 on any failure; a click test checks the exit statuses and that no file changes
- [x] 2.2 Run it on a scratch copy of a real change from the store (`app-graph__add-todo-sql-files`-style) with a deliberately missed blueprint edit; the gate fails on that file and passes once the node is patched

## 3. Docs and flow

- [x] 3.1 Document the gate in `docs/DEV/BUILD/open-app-spec.md` and `docs/DEV/openspec-change-flow-todo-sql.md`, add it to the command table of `CLAUDE.md`, and say that the last task of a change runs it; the commands in the text run as written
- [x] 3.2 Run the whole `pytest` suite and `openspec validate app-graph__add-archive-gate --strict`; both pass (374 passed; the two parked failures remain)
