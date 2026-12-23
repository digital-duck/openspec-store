# Proposal

## Why

`tasks.md` is a flat list written by hand, and it only loosely follows the blueprint: it says "blueprint first, then tests, then build" but not which nodes, in what order, with which tests. The blueprint already has all of that (nodes, `needs:`, `verification:`, build order). A plan derived from a blueprint change shows the whole build order as a graph and lets the checklist follow from it. See `docs/DEV/BUILD/open-app-spec.md`. This change builds on `app-graph__add-scenario-trace`, whose `covers:` ids each task carries.

## What Changes

- A blueprint patch lives in the change folder as `blueprint/<path>.graph.yaml`, full replacement files mirroring the app's blueprint layout.
- `appgraph tasks` compares that patch with the app's current blueprint and writes `blueprint/tasks.graph.yaml`: one task per added, changed or removed node, in build order, each with its tests and the scenarios it covers.
- `tasks.graph.yaml` is an ordinary app-graph file, so `appgraph validate` and `appgraph order` work on it.
- Hand-written tasks (gates, runbooks, phone checks) sit in the same file, marked as manual, and survive regeneration.

## Capabilities

### New Capabilities
- `app-graph/tasks-graph`: deriving a hierarchical, ordered task plan from a blueprint change.

### Modified Capabilities

## Impact

- `src/appgraph`: a new tasks module and the `appgraph tasks` command; reuses `load_domain`, `build_order` and the drift functions.
- `docs/DEV/BUILD/open-app-spec.md`, the command table in `CLAUDE.md`.
- No change to OpenSpec's files or CLI; the next change (`app-graph__add-tasks-md-render`) turns the graph into `tasks.md`.
