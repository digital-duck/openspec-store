# Proposal

## Why

To see where a repo stands against its plan, one command should produce its roadmap, whether the repo is named by store id or by path.

## What Changes

- Add `openspec-store roadmap --repo <store-id | path>`, which writes `openspec/roadmap.graph.yaml` in the OpenSpec root that holds the repo's specs.
- Add `--print-path`, which reports where the file lives without writing it.

The file's content, milestones (`openspec/milestones.yaml`) and progress are defined by `add-openspec-reader` in the `zinet` store.

**Out of scope:** parsing OpenSpec or computing progress here; editing milestones; committing or pushing; any web page (change `add-roadmap-page`, `ui` store).

## Capabilities

### New Capabilities
- `repo-roadmap`: generating the roadmap file of a repo named by store id or path.

### Modified Capabilities

## Impact

- `cli.py`, a small module for repo resolution, tests, README. Needs the `openspec` CLI on PATH.
- New required dependency `zinet>=0.4.0` (lightweight). `workgraph` stays in the `ui` extra; Python 3.10 stays supported.
