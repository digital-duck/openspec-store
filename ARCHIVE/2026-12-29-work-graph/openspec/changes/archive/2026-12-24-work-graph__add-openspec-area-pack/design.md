## Context

work-graph builds a graph per project through its area pack's processors (`processors.REGISTRY`: `ast`, `frontmatter`,
`annotations`, `arch`, `graflang`, ...). A processor returns `nodes`, `edges`, `refs` and `warnings`; `_tag` namespaces
ids by project and adds stage tags from the pack's `classifiers`; `_resolve_refs` turns `refs` into edges using each
node's `doc_id` (across all projects) and source path (within one). `derive_flow_edges` shows the pattern for a
post-merge derive step. Search (`query.build_docs`) builds one `Doc` per node and searches `label`, `kind`, `stages`,
`source_file`, `summary` and a file excerpt, so a node's `summary` is what search and embeddings see.

The store project (`graph-store`) holds specs and changes; the tests live in other projects (`work-graph`, `app-graph`,
...) built with the `develop` pack. The link between them therefore crosses projects.

## Goals / Non-Goals

**Goals**
- The SDD artifacts are nodes of the right grain, searchable and gap-checkable with no UI change.
- Scenario-to-test links work across projects and say how sure they are.
- Reuse: `extends`, the existing `annotations` processor and ref resolution, the existing gap engine.

**Non-Goals**
- The search page, semantic link proposals, predicate gaps, the blueprint overlay (follow-ups, see the proposal).
- Calling the `openspec` CLI, or validating OpenSpec files (the CLI's job); the processor reads leniently.

## Decisions

1. **Parse the files, do not shell out.** work-graph never executes anything from a project it ingests, and the layout
   (`### Requirement:`, `#### Scenario:`, `## ADDED Requirements`, `- [ ]`) is stable and small. A hand parser also lets
   malformed files warn rather than fail the whole build.
2. **One module, `openspec_graph.py`.** `processors.py` is already about 500 lines; the new code is registered there
   (`REGISTRY["openspec"]`, `STEP_LABELS`) and lives in its own file, as the recent split of `cli.py` did.
3. **Ids are readable slugs, carried as `doc_id`.** Authors cite them in a `# verifies:` comment, which the existing
   `annotations` processor and `_resolve_refs` already turn into an edge across projects, so no new reference mechanism is
   needed. The price: renaming a heading breaks citations. That is made visible, not hidden: the existing
   broken-reference warning names the test file and the id. A future `openspec` rename could add aliases.
4. **Grain: requirement and scenario are nodes; the change's design is one node.** Search should land on a requirement or
   a scenario. Splitting `design.md` into decisions would need conventions the files do not have; one node with a good
   summary and the file excerpt is enough for now. Tasks are nodes because they are few, have state, and "where was this
   decided or done" is a real search. Nodes are about 10 to 20 per capability, a few hundred in all.
5. **Deltas are nodes, not merged into the spec nodes.** A delta requirement says what a change did to a capability
   (`modifies` with an operation), which is the history search should show; the durable spec nodes stay what is true now.
   Archived changes keep their delta nodes, so "which change introduced this requirement" is a graph walk.
6. **Test-title links are `INFERRED`, citations `EXTRACTED`.** Scenario names are short ("Empty file") and test titles are
   free text, so a title match is a heuristic. Restricting it to test files of the project named like the scenario's repo
   removes some false positives, and labelling it `INFERRED` matches work-graph's existing rule that a person confirms
   inferred edges. **Revised while applying:** the first real build (store plus work-graph, zinet, app-graph) gave 164 title
   links, many wrong: one-word names such as `Create`, `Cancel`, `Save` matched dozens of unrelated tests. Names of fewer than
   two words are now never matched by title, and a name that fits more than three test files is treated as too generic; both
   are left to citation. That gave 32 links, which read as correct on a sample of 12. For gap purposes an `INFERRED` edge counts as a test (as `derive_flow_edges` edges already do); the
   confidence stays visible in the UI. Citations win: no `INFERRED` edge is added where an `EXTRACTED` one exists from the
   same file.
7. **Test titles are read when linking, not stored.** (Changed from "a `test_titles` processor added to `develop`".) The derive step
   runs after all projects are merged, next to `derive_flow_edges`; for each repo that has scenarios and a project in the workspace
   it reads that project's test-stage files from disk (Jest/Vitest `it(`/`test(` string literals, pytest `def test_` names, by regex,
   no execution). That leaves the `develop` pack and the stored graph untouched, and avoids a node or attribute per test in every code
   repo. The cost is one extra read of the test files at build time, only when scenarios exist.
8. **Gaps stay edge-based.** `scenario has no test`, `requirement has no scenario` and `change has no tasks` are ordinary
   expectations. "Every task ticked but change not archived" and "tasks 11 of 11 but design missing" are predicates on a node's
   own attributes, which the gap engine does not support; the `change` node carries `tasks_done`/`tasks_total`/`archived`
   so the UI can show them now, and a predicate gap can be a later change to `gap-analysis`.
9. **Delta scenarios are excluded from the test gap** with the expectation's existing `exclude` globs
   (`**/changes/**`): a scenario of a change in flight is not expected to have a test until the change is built.
10. **Stage tags by path**, through the pack's classifiers. The pack's `stages` replace `develop`'s (the `extends` rule is
    per key) and `ignore` is inherited. `processors` are **not** inherited (changed while applying): `develop`'s `docs` processor
    matches every `*.md` and would read each spec file a second time as a plain `document` node next to the typed ones, and the
    `extends` rule cannot subtract. The pack therefore lists its processors (Claude memory, code, `openspec`, a `docs` processor
    for README, CLAUDE.md, docs and skills only, and annotations).
11. **`repo` comes from the path or prefix.** A capability is `specs/<repo>/<cap>`; a change is `<repo>__<name>` (after an optional
    `<date>-` for archives). Top-level shared specs (`specs/<cap>/`) get `repo` unset. An `about` edge to the repo's project
    is added only when that project exists in the workspace. It is added by the derive step, not by the processor: a processor's edges
    are namespaced to its own project, so it cannot point at another project's node.

## Risks / Trade-offs

- **Noise on day one.** Most existing scenarios have no cited id and most titles will not match, so the first report has
  many "scenario has no test" gaps. That is the honest baseline; the UI and `workgraph gaps` can filter by repo.
- **Title matching false positives.** Mitigated by the repo restriction and the `INFERRED` label; a threshold on name
  length is not used because many real scenario names are two words.
- **Test-title regexes miss unusual styles** (computed titles, `describe.each`). Accepted: a missed title falls back to a
  gap, not to a wrong edge.
- **Same-author blind spot.** A link shows a test exists, not that it is right. Reported as such in the guide; mutation checks
  and the phone/manual gates remain outside this change.

## Migration

None for code. Existing specs need no edits. Teams adopt the convention gradually by adding `# verifies: <id>` comments to
tests (or by naming tests after scenarios); nothing breaks if they do not.

## Decided Later

12. **`--src` picks the pack from the layout.** `sources.workspace_from_sources` gives every source the same area (default
    `develop`). A source whose folder holds `openspec/specs/` or `openspec/changes/` SHALL get the `openspec` pack instead,
    unless the user named an area explicitly, which always wins. A code repo that only points at a store
    (`openspec/config.yaml` with `store:`, no `specs/` or `changes/`) stays `develop`. The `openspec` pack extends `develop`, so a
    repo with local specs still gets its code processed. Decided with the user on 2026-12-12.

## Findings from applying

Store plus work-graph, zinet and app-graph built in 9 seconds. Store nodes: 22 capabilities, 80 requirements, 158 scenarios, 23 changes,
106 deltas, 252 tasks, 20 designs; the capability and requirement counts equal `openspec list --specs` exactly.

- **Gap baseline:** 137 of the 158 scenarios have no test for these four repos (`book-graph`, `cve-coder`, `data-graph`, `graflang`,
  `spl-py` were not in the workspace and so show all their scenarios as untested). By repo with its project present: app-graph 55 of 68,
  work-graph 11 of 15, zinet 11 of 15. Citing ids in tests is how this number goes down.
- **Search:** semantic search (Ollama, `nomic-embed-text`) puts the scenario `Malformed YAML` first for "what happens when the yaml is
  broken or not parseable". Keyword search finds the exact phrase's requirement, but at rank 9 of 200, behind tasks and archived deltas that
  repeat the words. The search UI should default to capability, requirement and scenario, and show deltas and tasks as history.
- **Project names:** `--src` names a project after its folder, but the store's repo token can differ (`SPL.py` is repo `spl-py`, which avoids the
  dot in names). A repo is therefore matched to a project ignoring case and punctuation (`slug`), so no workspace file is needed.
- **Deltas duplicate durable text:** an archived change's delta repeats the requirement it merged, so it ranks next to it in search.
