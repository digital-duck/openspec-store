# Proposal

## Why

OpenSpec's `apply` reads `tasks.md`, ticks its checkboxes and treats it as the live state. The plan from `app-graph__add-tasks-graph` is richer but is not that file. A renderer closes the gap, but a naive one would overwrite ticks made during `apply`. See `docs/DEV/BUILD/open-app-spec.md`.

## What Changes

- `appgraph tasks --render` writes `tasks.md` from `blueprint/tasks.graph.yaml`: numbered groups, one checkbox per task, each with how it is verified, and the task id in a comment.
- Before it replaces an existing `tasks.md`, it copies that file to `tasks-<timestamp>.md` in the change folder.
- Tasks already ticked in the old file are ticked in the new one, matched by id.
- `appgraph tasks --check` reports tasks that are in one of `tasks.md` and `tasks.graph.yaml` and not the other.
- The stub `tasks.md` that `openspec propose` writes is archived like any other and replaced.

## Capabilities

### New Capabilities
- `app-graph/tasks-render`: rendering a task plan into OpenSpec's `tasks.md` without losing progress, and checking the two stay in step.

### Modified Capabilities

## Impact

- `src/appgraph`: a renderer and a checker in the tasks module, two options on `appgraph tasks`.
- Change folders gain `tasks-<timestamp>.md` files, which archive with the change; OpenSpec looks for the exact path `tasks.md` only, so they are ignored by it.
- Depends on `app-graph__add-tasks-graph`, whose task ids are the node ids.
