Code lives in the work-graph repo (`/home/gongai/projects/digital-duck/work-graph`); run its tests from there. Do
`work-graph__add-extends-to-area-packs` first: this change needs `extends`.

## 1. Fixture and parser

- [x] 1.1 Build a small fixture store under `tests/fixtures/openspec_store/` (two repos, one capability with 2 requirements and 3 scenarios, one active change with a MODIFIED and an ADDED delta and a half-ticked `tasks.md`, one archived change, one malformed spec)
- [x] 1.2 Create `src/workgraph/openspec_graph.py` with the parsers: spec (capability, requirements, scenarios, Purpose), change (proposal Why, `tasks.md` checkboxes, design), and delta (`## ADDED|MODIFIED|REMOVED|RENAMED Requirements`); lenient, each failure becomes a warning naming the file
- [x] 1.3 Slug and id rules (`<repo>/<cap>#<req>/<scen>`, numeric suffix and warning on a duplicate slug), `repo` from path or `<date>-<repo>__` prefix

## 2. Processor and pack

- [x] 2.1 The `openspec` processor: emit nodes (`capability`, `requirement`, `scenario`, `change`, `delta`, `task`, `design`) with `doc_id`, `summary`, `repo`, task counts and `archived`, and the `part_of`, `task_of`, `design_of`, `modifies` edges
- [x] 2.2 `about` edge to the repo's project when the workspace has one (no edge and no warning otherwise)
- [x] 2.3 Register `openspec` in `REGISTRY` and `STEP_LABELS` in `processors.py`
- [x] 2.4 Write `src/workgraph/areas/openspec.yaml`: `extends: develop`, the SDD stages and path classifiers, flow relations (`verifies` from `verify` to `spec`), the three expectations (delta scenarios excluded by `**/changes/**`), and a processor entry matching `**/openspec/**/*.md`; check `validate_pack("openspec")` is empty
- [x] 2.5 Check that requirement and scenario `summary` reaches search (`query.build_docs`), and that `design` nodes are searchable (summary or `EXCERPT_KINDS`)
- [x] 2.6 In `sources.py` (`workspace_from_sources`) choose the `openspec` pack for a source with `openspec/specs/` or `openspec/changes/` when no area was named; an explicit area wins; test the three scenarios

## 3. Scenario to test links

- [x] 3.1 Read test titles when linking (Jest/Vitest `it`/`test` string titles and pytest `def test_` names) from the test files of the scenario's repo; no processor and no change to `develop`
- [x] 3.2 Derive step after the merge in `pipeline.py`: normalised scenario-name containment in a title of a test file of the project named like the scenario's repo, edge `verifies` with confidence `INFERRED` and the title attached; skip where a `verifies` edge from the same file exists; names of fewer than two words, and names that fit more than three test files, are not matched
- [x] 3.3 Confirm a `# verifies: <scenario id>` comment in another project resolves through the existing `annotations` processor and `_resolve_refs`; fix the id-to-`doc_id` normalisation (`make_id`) if it does not

## 4. Tests (`tests/test_openspec_processor.py`)

- [x] 4.1 One test per scenario of the delta spec: node counts and `part_of` edges, summaries, ids and the citation edge, broken citation warning, change and delta and task nodes, archived flag, `about` edge present and absent, title match and the repo restriction, the three gaps and the delta exclusion, pack validation, malformed spec warning
- [x] 4.2 Regression: the `develop` pack's existing tests still pass with `test_titles` added

## 5. Verify on the real store and document

- [x] 5.1 Build a workspace with `graph-store` (area `openspec`) and `work-graph` (area `develop`) and record in the change's notes: node counts per kind, number of "scenario has no test" gaps per repo, number of `INFERRED` links, and a sample of 10 for review (false positives)
- [x] 5.2 Confirm `workgraph search` finds a requirement by a phrase and by meaning (`--semantic`), landing on the requirement node and not the file
- [x] 5.3 Document the pack, the `# verifies:` convention and the id format in the User Guide ("OpenSpec stores"); add a `CHANGELOG.md` entry
- [x] 5.4 Run the full work-graph test suite; run `openspec validate "work-graph__add-openspec-area-pack" --strict --store graph-store`

## 6. Found in review

- [x] 6.1 A repo that keeps its own specs (pack `openspec`) tags its test files `verify`, not `test`, so no scenario was linked by title: `derive_openspec_links` now counts a file in the stage `test` or `verify` as a test; regression test `test_a_repo_that_keeps_its_own_specs_gets_title_links_too`
