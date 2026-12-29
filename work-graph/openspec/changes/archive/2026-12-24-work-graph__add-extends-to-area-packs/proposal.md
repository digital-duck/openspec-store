# Proposal

## Why

Area packs are single YAML files with no inheritance, so a specialised pack (the planned `openspec` pack, a future
`app` overlay) has to copy `develop.yaml` and then drift from it: a new ignore pattern or a new code processor added to
`develop` never reaches the copy. One small loader feature, `extends:`, lets a pack name a base and state only what
differs. It is a prerequisite of `work-graph__add-openspec-area-pack` and useful to any user-written pack.

## What Changes

- A pack may declare `extends: <pack name or path>`. The loader reads the base first and applies the child on top.
- Merge rule, per top-level key: a key the child sets **replaces** the base's value; a key the child omits is
  **inherited**. `area` (the pack's own name) is never inherited and stays required. No list is merged item by item.
- Chains work (`c` extends `b` extends `a`); a cycle, or a base that does not exist, is a load error naming the chain.
- The stage-reference check (`Area.load` raises, `validate_pack` lists) runs on the merged result, so a child that
  replaces `stages` but inherits an `expectations` list naming an old stage is rejected.
- `validate_pack` follows `extends` and reports problems in the merged pack, plus its own problems (cycle, missing base).
- The built-in packs are unchanged and keep working without `extends`.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `work-graph/area-packs`: adds the requirements for `extends` (merge rule, chains, cycle and missing-base errors,
  validation of the merged pack).

## Impact

- Code: `src/workgraph/area.py` (`Area.load`, `validate_pack`, a raw-pack loader that resolves the chain).
- Tests: `tests/test_areas.py`. Docs: the area-pack section of `docs/GUIDE/User-Guide.md` and `CHANGELOG.md`.
- No change to graph building, gaps or the UI. No new dependency.
- Out of scope: item-level merge or removal of inherited list entries (`drop:`), multiple bases, several areas on one
  project. Revisit only if a real pack needs them.
