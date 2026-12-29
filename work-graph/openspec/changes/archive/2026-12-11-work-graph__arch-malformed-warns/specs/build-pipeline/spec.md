## MODIFIED Requirements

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

#### Scenario: Malformed architecture graph
- **WHEN** an `*.arch.yaml` file has a layer, group or node that is not a mapping and the architecture check raises
- **THEN** the build completes, the warnings include one line naming the file and the cause, and the components that are valid in that file are still in the graph
