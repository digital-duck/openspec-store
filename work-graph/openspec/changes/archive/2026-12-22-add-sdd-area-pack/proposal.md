# Proposal

## Why

Spec-driven development is a method, and OpenSpec is one way to store its artifacts. The `openspec` area pack ties the lifecycle to the tool and has no place for exploration. One pack named `sdd` should describe the method.

## What Changes

- **BREAKING** Rename the `openspec` area pack to `sdd` ("Spec-driven development"). The name `openspec` keeps working with a warning.
- **BREAKING** Stages become explore, plan, design, build, verify, archive (was proposal, spec, design, tasks, build, verify, archived).
- Index an optional `explore.md` in a change folder.
- A workspace with an OpenSpec layout picks `sdd` automatically.

**Out of scope:** reading other spec-driven tools' layouts; renaming the `openspec` processor, which names the file format it reads; milestones in work-graph; creating `explore.md` files.

## Capabilities

### New Capabilities
- `sdd-lifecycle`: the spec-driven stages and how artifacts are placed in them.

### Modified Capabilities
- `area-packs`: `openspec` becomes a legacy name of `sdd`.

## Impact

- `areas/openspec.yaml` becomes `areas/sdd.yaml`; `area.py`, `sources.py`, `openspec_graph.py`, tests and docs.
- Saved filters or custom packs naming the old stages need updating.
- Uses the `explore.md` support of `add-openspec-reader` (`zinet` store).
- Follows `use-zinet-openspec-reader`, so the parser switch is verified against unchanged output first.
