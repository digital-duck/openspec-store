# Proposal

## Why

zinet takes over OpenSpec parsing (change `add-openspec-reader`); keeping work-graph's own copy would let the two drift. The new `openspec/roadmap.graph.yaml` files also match work-graph's GraphLang file pattern and would be indexed as workflows.

## What Changes

- The `openspec` processor reads artifacts with `zinet.openspec` and keeps building the same nodes and edges.
- The `graflang` processor indexes a `*.graph.yaml` as a GraphLang graph only when it is one, so roadmap files are skipped.

**Out of scope:** milestone nodes or roadmap views in work-graph; changes to ids, node kinds or area packs.

## Capabilities

### New Capabilities

### Modified Capabilities
- `build-pipeline`: add which `*.graph.yaml` files count as GraphLang graphs.

## Impact

- `openspec_graph.py`, `processors.py`, tests; requires `zinet>=0.4.0`.
