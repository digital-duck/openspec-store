# Proposal

## Why

OpenSpec is how the graph repos plan and record work, and the store (`graph-store`) already holds 22 capabilities and
dozens of changes. work-graph can build, search, browse and gap-check a graph of a repository, but it reads an OpenSpec
store as a pile of untyped markdown files: one node per file, no requirements, scenarios, changes or tasks, so a search
lands on a 9-requirement file and "which scenario has no test" cannot be asked. Turning the spec-driven method into a graph
grammar (an `openspec` area pack) gives search and the Streamlit UI the right unit (a requirement or a scenario), gives gap
analysis the questions SDD cares about, and is the read-only traceability half of the planned OpenAppSpec idea.

## What Changes

- A new area pack `openspec` that **extends `develop`** (needs `work-graph__add-extends-to-area-packs`) for its `ignore` list,
  replaces its stages with the SDD flow (`proposal`, `spec`, `design`, `tasks`, `build`, `verify`, `archived`), and lists its own
  processors, because `develop`'s `docs` processor would read every spec file a second time as a plain document.
- A new processor `openspec` that reads an OpenSpec root (`openspec/specs`, `openspec/changes`, `changes/archive`)
  without calling the `openspec` CLI and emits typed nodes: `capability`, `requirement`, `scenario`, `change`, `delta`
  (a requirement inside a change's spec delta, with its operation), `task` (with done or open) and `design`.
- Stable, readable ids (`<repo>/<capability>#<requirement>/<scenario>`) that a test can cite with the existing
  `# verifies: <id>` annotation, so scenario-to-test edges resolve across projects.
- A derive step after the merge that links a scenario to the test files of its repo whose title contains the scenario's name,
  labelled `INFERRED` so a person can review it. Only names of two or more words are matched, and a name that fits more than
  three test files is left to citation. Test names are read from the test files at link time: `develop` and the stored graph are unchanged.
- `--src` picks the `openspec` pack for a folder with `openspec/specs/` or `openspec/changes/` when no area is named (`--area` now defaults to nothing).
- Gap expectations in the pack: scenario has no test, requirement has no scenario, active change has no tasks.
- Nodes carry their `repo` (from the `<repo>/` path or `<repo>__` prefix) and point at the repo's project when the
  workspace has it.

## Capabilities

### New Capabilities

- `work-graph/openspec-graph`: how an OpenSpec root becomes graph nodes and edges (ids, kinds, deltas, tasks, archive
  state, repo), how scenarios are linked to tests, and which gaps the pack reports.

### Modified Capabilities

None. Gap evaluation itself (`work-graph/gap-analysis`) is unchanged: every rule here is an ordinary "node needs an edge" expectation.

## Impact

- Code: new `src/workgraph/openspec_graph.py` (processor and the scenario-test derive step), new
  `src/workgraph/areas/openspec.yaml`, registration in `processors.py` (`REGISTRY`, `STEP_LABELS`), a call to the derive
  step in `pipeline.py`, layout detection in `sources.py` and the `--area` default in `cli/_common.py`.
- Tests: new `tests/test_openspec_processor.py` over a small fixture store and code project (`tests/fixtures/`, not collected by pytest).
- Docs: User Guide section "OpenSpec stores"; `CHANGELOG.md`.
- Depends on `work-graph__add-extends-to-area-packs`; no new Python dependency.
- Out of scope, to be follow-ups: the Streamlit search page in graph-store (fused keyword, semantic and fuzzy ranking),
  semantic proposals of scenario-test links, "all tasks ticked but not archived" (needs predicate gaps, not edge gaps),
  the app-graph blueprint overlay, and rewriting the store's existing tests and scenarios to carry ids.
