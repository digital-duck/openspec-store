# Proposal

## Why

The process says the blueprint changes with the code, but nothing checks it before a change is archived. The top-bar change drifted exactly this way: code and tests changed, the blueprint did not (`docs/DEV/openspec-change-flow-todo-sql.md`). The earlier changes give the pieces (trace, plan, render); this one makes them a gate that runs before `openspec archive`. See `docs/DEV/BUILD/open-app-spec.md`.

## What Changes

- `appgraph gate` checks a change against the app and the code repo and prints a pass or fail line per check.
- Checks: the blueprint patch has landed in the app's blueprint; the whole blueprint validates; scenario trace has no unknown ids; every plan task is ticked in `tasks.md`; every code file changed since a base ref belongs to a touched node.
- It exits 1 on any failure and changes nothing.
- The gate is a command, not a change to OpenSpec: the last task of a change's `tasks.md` runs it.

## Capabilities

### New Capabilities
- `app-graph/archive-gate`: the pre-archive check that a change's blueprint, code, tests and tasks agree.

### Modified Capabilities

## Impact

- `src/appgraph`: a gate module and the `appgraph gate` command, using `validate`, `trace`, the drift functions and git.
- `docs/DEV/BUILD/open-app-spec.md`, `docs/DEV/openspec-change-flow-todo-sql.md` and the command table in `CLAUDE.md`.
- Depends on `app-graph__add-scenario-trace`, `app-graph__add-tasks-graph` and `app-graph__add-tasks-md-render`.
