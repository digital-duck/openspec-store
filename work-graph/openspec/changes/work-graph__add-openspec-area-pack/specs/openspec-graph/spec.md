## ADDED Requirements

### Requirement: Specs become capability, requirement and scenario nodes
For each `specs/<repo>/<capability>/spec.md` the `openspec` processor SHALL emit a `capability` node, a `requirement` node per `### Requirement:` heading and a `scenario` node per `#### Scenario:` heading, joined by `part_of` edges. Each node SHALL carry `repo` from the path and a summary: the Purpose, the requirement statement, or the WHEN/THEN lines.

#### Scenario: Spec with two requirements
- **WHEN** `specs/zinet/graph-loading/spec.md` has 2 requirements with 3 and 1 scenarios
- **THEN** the graph holds 1 capability, 2 requirement and 4 scenario nodes with 6 `part_of` edges, all with `repo` `zinet`

#### Scenario: Requirement text is searchable
- **WHEN** a requirement says "SHALL fail as a load error that names the file"
- **THEN** that sentence is the node's summary, so keyword and semantic search match it

### Requirement: Ids are stable and citeable
Ids SHALL be `<repo>/<capability>`, `<repo>/<capability>#<slug>` and `<repo>/<capability>#<slug>/<slug>`, each slug being the heading lowercased with runs of non-alphanumeric characters replaced by `-`. The id SHALL be carried as `doc_id` so a reference from any project resolves. A duplicate slug under one parent SHALL get a numeric suffix and one warning.

#### Scenario: Test cites a scenario
- **WHEN** a test file in another project holds `# verifies: zinet/graph-loading#empty-file-loads-as-no-nodes/empty-file`
- **THEN** a `verifies` edge from that file to the scenario node is created and its confidence is `EXTRACTED`

#### Scenario: Renamed heading breaks the citation visibly
- **WHEN** a test cites an id whose heading has since been renamed
- **THEN** the build reports a broken-reference warning naming the file and the id

### Requirement: Changes become change, delta, task and design nodes
For each change folder, active or archived, the processor SHALL emit a `change` node (Why as summary, `repo`, `archived`, done and total task counts), a `task` node per checkbox with its state and a `task_of` edge, a `delta` node per spec-delta requirement with its operation and a `modifies` edge to its capability, and a `design` node with a `design_of` edge.

#### Scenario: Active change with partial progress
- **WHEN** an active change has 11 tasks of which 2 are ticked and one MODIFIED requirement in a delta
- **THEN** its `change` node reports 2 of 11 done, 11 `task` nodes exist (2 `done`), and one `delta` node has operation `MODIFIED` and a `modifies` edge to the capability

#### Scenario: Archived change
- **WHEN** a folder is `changes/archive/2026-12-10-zinet__code-review`
- **THEN** its `change` node has `archived` true and `repo` `zinet`

### Requirement: Nodes point at their repo
A capability or change node SHALL carry `repo`. When the workspace holds a project named like the repo (equal after lowercasing and
replacing runs of non-alphanumeric characters with `-`), the build SHALL add an `about` edge to it; otherwise no edge and no warning.

#### Scenario: Repo project present
- **WHEN** the workspace has projects `graph-store` and `work-graph`, and a capability is `work-graph/gap-analysis`
- **THEN** the capability has an `about` edge to project `work-graph`

#### Scenario: Name differs by case and punctuation
- **WHEN** the workspace has a project `SPL.py` and a capability is `spl-py/rag-stores`
- **THEN** the capability has an `about` edge to project `SPL.py`

### Requirement: Scenarios link to tests by title
After the projects are merged, the build SHALL read the test names of each test file of the project named like a scenario's repo (the same rule as above)
(Jest and Vitest `it` and `test` titles, pytest `def test_` names) and SHALL add an `INFERRED` `verifies` edge, carrying the title,
from a test file to a scenario whose normalised name occurs in a normalised title, unless a `verifies` edge from that file already exists.

#### Scenario: Title contains the scenario name
- **WHEN** a Jest file in project `app-graph` has `it('a blank title sends nothing')` and a scenario of repo `app-graph` is named `Blank title`
- **THEN** a `verifies` edge from that file to the scenario exists with confidence `INFERRED` and the title attached

#### Scenario: Same words, other repo
- **WHEN** the same title appears in a test file of project `zinet` and the scenario's repo is `app-graph`
- **THEN** no edge is created

#### Scenario: A citation is not duplicated
- **WHEN** a test file cites a scenario with `# verifies:` and one of its titles also names the scenario
- **THEN** the file has one `verifies` edge to it, with confidence `EXTRACTED`

### Requirement: Generic scenario names are not claimed by title
A scenario name of fewer than two words SHALL NOT be matched by title, and a name that occurs in titles of more than three test files
of its repo SHALL NOT be matched to any of them. Such a scenario can still be linked by citation.

#### Scenario: One-word name
- **WHEN** a scenario is named `Create` and many test titles contain the word
- **THEN** no title edge is made, and `# verifies: <its id>` in a test still links it

#### Scenario: Name that fits many files
- **WHEN** a two-word scenario name occurs in titles of four test files
- **THEN** none of them is linked by title

### Requirement: The pack reports SDD gaps
The `openspec` pack SHALL declare these expectations: a `scenario` of a durable spec (not of a change delta) with no
incoming `verifies` edge reports "scenario has no test"; a `requirement` with no incoming `part_of` edge from a scenario
reports "requirement has no scenario"; a `change` that is not archived and has no incoming `task_of` edge reports "change
has no tasks". An `INFERRED` `verifies` edge SHALL satisfy the first rule.

#### Scenario: Untested scenario
- **WHEN** a durable scenario has no `verifies` edge from any test
- **THEN** `find_gaps` returns one gap for it with the message "scenario has no test"

#### Scenario: Delta scenarios are not gaps
- **WHEN** a scenario sits in an active change's spec delta
- **THEN** it yields no "scenario has no test" gap

### Requirement: The pack extends develop with the SDD flow
The `openspec` pack SHALL extend `develop`, define the stages `proposal`, `spec`, `design`, `tasks`, `build`, `verify` and
`archived`, tag nodes by path (`changes/archive/**` as `archived`, a change's `proposal.md` as `proposal`, `design.md` as
`design`, `tasks.md` as `tasks`, any `specs/**` as `spec`), and pass `validate_pack` with no problems.

#### Scenario: Pack validates
- **WHEN** `validate_pack("openspec")` runs
- **THEN** it returns an empty list

### Requirement: Malformed OpenSpec files warn instead of failing
A file the processor cannot read as it expects (a spec with no requirements, a delta with an unknown operation heading, an
unreadable file) SHALL produce one warning naming the file and SHALL NOT stop the build; the rest of the store SHALL still
be processed.

#### Scenario: Spec with no requirement headings
- **WHEN** a `spec.md` has a Purpose but no `### Requirement:` heading
- **THEN** its capability node is emitted, one warning names the file, and the build completes

### Requirement: Source folders with an OpenSpec layout get the pack
When a source given by `--src` holds an `openspec/specs/` or `openspec/changes/` folder and the user named no area, the
source SHALL be built with the `openspec` pack; any other source SHALL keep the default area. An area named by the user
SHALL always win.

#### Scenario: Store folder
- **WHEN** `--src` is a folder with `openspec/specs/` and no area is named
- **THEN** its project uses the `openspec` pack

#### Scenario: Code repo that only points at a store
- **WHEN** `--src` is a folder whose `openspec/` holds only `config.yaml`
- **THEN** its project uses the default area

#### Scenario: Area named explicitly
- **WHEN** `--src` is a store folder and the user passes `--area develop`
- **THEN** its project uses `develop`
