# Proposal

## Why

OpenSpec has no roadmap or milestone concept, and its folders are parsed inside work-graph, which pulls in PyTorch. A lightweight reader in zinet lets graph-store, work-graph and others share one parsing of OpenSpec artifacts, with milestones added as part of it.

## What Changes

- Add `zinet.openspec`: read an OpenSpec root into specs, changes (artifact presence including an optional `explore.md`, tasks, deltas) and the store id, taking over the logic in work-graph's `openspec_graph.py`.
- Add milestones from a hand-written `openspec/milestones.yaml`, with `must`/`optional` items, optional S/M/L size and progress.
- Build a roadmap as a graph.yaml graph that references the OpenSpec `.md` files, and load it back as plain data for user interfaces.

**Out of scope:** finding the OpenSpec root or calling the `openspec` CLI; writing into any repo (callers do); work-graph's node and edge model; editing milestones; schemas other than `spec-driven`. No change to the graph.yaml format.

## Capabilities

### New Capabilities
- `openspec-reading`: reading an OpenSpec root's specs and changes as data.
- `openspec-roadmap`: milestones and progress over those artifacts, expressed as a graph.

### Modified Capabilities

## Impact

- New `src/zinet/openspec/`, tests, README (the package now also reads OpenSpec), version 0.4.0. No new dependency; Python 3.10 stays supported.
- Consumers: `add-roadmap-command` (graph-store), `use-zinet-openspec-reader` (work-graph), `add-roadmap-page` (ui).
