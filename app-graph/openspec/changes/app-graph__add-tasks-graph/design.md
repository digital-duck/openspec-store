# Design

## Context

`load_domain` reads a graph into `form_graph`, a DAG with prerequisite-to-dependent edges, and `build_order()` returns a generation order from it. The drift functions (`structural_drift`, `interface_drift`, `behavior_drift`, `implementation_drift`) already compare two blueprints by node id. Task plans can reuse all of this if they are ordinary graphs. See proposal.md for motivation.

## Goals / Non-Goals

**Goals:**
- A plan that is a normal `.graph.yaml`: loadable, validatable, ordered by existing code.
- A patch format with no new syntax.

**Non-Goals:**
- Writing `tasks.md` (next change).
- Producing the blueprint patch; a person or a recipe does that.
- Estimating effort or assigning people.

## Decisions

- **Plan = a graph of tasks.** Each task is a `form.nodes` entry (`kind: task`) with `depends_on:` edges, `group:` (the blueprint part, giving the hierarchy), `node:` (the blueprint node), `files:`, `tests:`, `covers:`, and `manual: true` where hand-written. Then `acyclic`, `build_order` and `validate` work unchanged. Alternative: a bespoke YAML list. Rejected: it would need its own ordering and checks.
- **Patch = whole files, not diffs.** The change's `blueprint/` holds the new version of each touched file at its normal relative path; "what changed" comes from comparing with the base. No diff syntax to learn or to drift, and the folder can be copied into the app as is. Alternative: unified diffs or per-node fragments. Rejected: fragile to merge and unreadable.
- **A node is touched when any drift component differs for it** (spec, interface, verification, edges). Dependents that merely depend on a changed node are not tasks; the command lists them as a note, since an interface change often means they need a look.
- **Order = build order of the patched blueprint, filtered to touched nodes**, then groups by part. Task dependencies are the node dependencies among touched nodes; an untouched node in between is skipped over, keeping the edge between its touched neighbours.
- **Manual tasks are kept by marker.** Generated entries carry `generated: true`; regeneration deletes those and writes new ones, leaving the rest. Ids of generated tasks are the node ids, so a task keeps its id across runs (the next change relies on this to carry over ticks).
- **Base = the app's blueprint folder given by `--base`.** The default is the folder that holds the patch's counterpart files, found from `--app` or by the CLI option; the command needs no git.

## Risks / Trade-offs

- A whole-file patch hides what the author meant to change in a large file → the plan names touched nodes, which is the readable summary.
- A node renamed in the patch looks like one removal and one addition → two tasks; the plan notes node pairs with the same `file:` as a likely rename.
- Dependents of a changed node get no task → the note lists them; the archive gate (`app-graph__add-archive-gate`) still checks that the whole blueprint validates and that tests pass.
