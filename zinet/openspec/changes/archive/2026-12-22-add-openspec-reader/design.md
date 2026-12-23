# Design

## Context

zinet owns the graph.yaml format: three layers (primitives, concepts, applications), nodes with `id`, `label`, `deps`, `edge_types`, `meta`, and no other keys. work-graph's `openspec_graph.py` holds the current OpenSpec parsing, mixed with its own node building.

## Goals / Non-Goals

**Goals:** plain data from the reader, usable without graph concepts; a roadmap that existing zinet tools can validate and draw.

**Non-Goals:** a new graph schema; requirement-level planning.

## Decisions

**Two modules.** `zinet.openspec.reader` returns plain specs, changes and parsed markdown; `zinet.openspec.roadmap` adds milestones and builds the graph. work-graph uses only the first.

**Mapping to layers.** No schema change:

| Layer | Nodes | `deps` |
|---|---|---|
| primitives | documents: `doc:<change>/explore`, `proposal`, `design`, `tasks`, delta specs | none |
| concepts | `change:<name>`, `spec:<capability>` | a change on its documents; a spec on the changes touching it |
| applications | `milestone:<id>` | its items' changes |

`meta` holds everything else: `path` (relative to `openspec/`), state, task counts, archive date, a change's milestone (none means unassigned), a spec's `modified_by`, and a milestone's goal, target, `must`, `optional`, sizes and progress. Alternative, a `roadmap:` top-level key, would be rejected by the schema.

```yaml
version: "1.0"
primitives:
  - {id: "doc:add-review-console/tasks", meta: {path: changes/add-review-console/tasks.md}}
concepts:
  - id: "change:add-review-console"
    deps: ["doc:add-review-console/tasks"]
    meta: {state: complete, tasks: {done: 13, total: 13}, milestone: mvp-1}
  - id: "spec:review-api"
    deps: ["change:add-review-console"]
    meta: {state: draft}
applications:
  - id: "milestone:mvp-1"
    deps: ["change:add-review-console"]
    meta: {must: [{change: add-review-console}], optional: [], progress: {must_done: 0, must_total: 1}}
```

**Planned items** are change nodes with no dependencies and `state: planned`. They pass `zinet validate`; `--strict` reports them as not reducible, which is accurate.

**State lives in files.** `milestones.yaml` is the hand-written input; the graph is derived from it and the OpenSpec folders.

**Deterministic.** No timestamps or absolute paths; documents and concepts ordered by id, milestones and items as written.

**Change names.** The folder name without the archive date. If two folders share it, the active one (else the newest archive) takes it and the others keep the folder name. Milestone items also match legacy `<repo>__<name>` folders.

## Risks / Trade-offs

- [Two copies of the parser until work-graph switches] → that change follows directly.
- [OpenSpec layout changes; stores are beta] → one place to fix; fixtures cover the layout.
- [zinet grows beyond graph.yaml] → keep it in its own subpackage that the core does not import.

## Migration Plan

Additive; release 0.4.0 before consumers require it.
