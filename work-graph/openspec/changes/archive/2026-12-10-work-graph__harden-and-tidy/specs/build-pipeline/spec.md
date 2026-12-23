## ADDED Requirements

### Requirement: Workspace build produces a tagged, linked graph
The build SHALL process every project of a workspace with the processors its area pack lists, tag each node with
its project, area, kind and validated stage tags, resolve cross-references into edges, derive the area's flow
relations, and return the graph, its communities and a list of warnings. Clustering SHALL run on knowledge nodes
only, never on stage or project nodes.

#### Scenario: Every knowledge node is owned
- **WHEN** a workspace builds
- **THEN** each node other than the pack's own process nodes (`stage:*` and `process:*`, which belong to an area or to none, never to a project) has a `kind`, a `project` and an `area`, including stub nodes graphify adds for unresolved imports, which become `external` nodes owned by the importing project

#### Scenario: Process nodes do not skew clusters
- **WHEN** communities are computed
- **THEN** stage and project nodes are excluded from the clustered graph

### Requirement: Stage tags are validated against the area pack
A node's stage tags SHALL come from its own tags plus the pack's path classifiers, and only tags the pack defines
SHALL be kept. An unknown tag SHALL be dropped and reported as a warning naming the file and the area.

#### Scenario: Unknown stage tag
- **WHEN** a document declares a stage tag that the area pack does not define
- **THEN** the tag is not attached to the node and the build warns with the file path and area name

### Requirement: Broken references are warnings
A frontmatter or annotation reference whose source or target cannot be resolved to a node SHALL produce a warning
naming the file, the relation and the target. The build SHALL continue.

#### Scenario: Reference to a missing document
- **WHEN** a file declares `verifies: REQ-9` and no node has that id
- **THEN** no edge is created and the warnings include the file and `verifies: REQ-9`

### Requirement: Degraded inputs are reported, not hidden
When an optional input cannot be read and the build falls back to a narrower behaviour, the build SHALL say so in
its warnings (or, for a file comparison, in the note it prints) and SHALL name the cause. The build SHALL NOT fail
because of it.

#### Scenario: GraphLang error catalogue unreadable
- **WHEN** a project has GraphLang files and GraphLang is not importable or its error catalogue cannot be parsed
- **THEN** the build completes, every error code the files use must be defined in the project, and the warnings include one line saying the shipped catalogue was not loaded and why

#### Scenario: YAML and JSON cannot be compared
- **WHEN** a domain YAML file is newer than its JSON file and the comparison itself fails (for example the YAML does not parse)
- **THEN** the stale-file note for that file says the files could not be compared, with the reason, instead of only saying the YAML is newer
