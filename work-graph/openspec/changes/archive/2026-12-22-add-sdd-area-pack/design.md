# Design

## Context

`areas/openspec.yaml` extends `develop` and tags artifacts by path. `LEGACY_AREAS` already maps retired pack names with a warning.

## Goals / Non-Goals

**Goals:** one spec-driven pack with method vocabulary; old workspaces keep working.

**Non-Goals:** a plugin interface for other layouts.

## Decisions

**One renamed pack.** Alternative, a second pack using `extends`, would leave two packs reading the same files and an unclear automatic choice.

**Stage placement.**

| Stage | Artifacts |
|---|---|
| explore | `explore.md` |
| plan | `proposal.md`, delta specs, durable specs |
| design | `design.md`, decision records |
| build | `tasks.md`, code (default) |
| verify | tests |
| archive | archived changes |

Specs get no stage of their own: they state what is planned. Archive leads back to plan, since it updates the durable specs. The expectations (scenario has no test, requirement has no scenario, change has no tasks) are kept under the new stage ids.

**Explore notes are optional.** No expectation reports their absence. The shared reader (`zinet.openspec`, change `add-openspec-reader`) returns `explore.md`; the processor turns it into a node. A folder holding only `explore.md` is a change in the explore stage.

**State:** all derived from files.

## Risks / Trade-offs

- [Old stage ids in user files] → called out as breaking; validation names unknown stages.
- [OpenSpec may treat a folder with only `explore.md` as incomplete] → check with `openspec validate` during implementation.

## Migration Plan

Old workspaces load through the alias; `workgraph utils migrate` rewrites them.

## `openspec` and `explore.md` (checked with openspec 2.4.1)

A change holding `explore.md` beside its proposal, deltas and tasks passes `openspec validate --strict`, and `openspec status` ignores the file. A folder holding only `explore.md` is listed with "No tasks"; `validate` fails it for having no deltas, as it would any folder without them. So exploration notes are safe to keep, and an explore-only change is valid only once it gets deltas.
