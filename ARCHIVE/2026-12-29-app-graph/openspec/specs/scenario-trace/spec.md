# scenario-trace Specification

## Purpose

Ties each behaviour scenario in an OpenSpec spec to the blueprint node whose tests check it, so that missing tests and stale links are reported instead of discovered late.

## Requirements

### Requirement: Scenario ids
The tool SHALL give every scenario in a spec an id built from the capability path, the requirement name and the scenario name, in the form `<capability-path>#<requirement>/<scenario>`, with each name lower-cased and its runs of non-alphanumeric characters turned into one hyphen.

#### Scenario: Id from headings
- **WHEN** the capability `app-graph/mobile-notes` has a requirement `Note list` with a scenario `Empty list`
- **THEN** its id is `app-graph/mobile-notes#note-list/empty-list`

#### Scenario: Renamed scenario
- **WHEN** a scenario's heading is renamed after a blueprint listed its old id
- **THEN** the old id no longer matches any scenario and is reported as unknown

### Requirement: Declaring coverage
A blueprint's top-level `verification:` entry SHALL accept an optional `covers:` list of scenario ids, naming the scenarios that entry's tests check.

#### Scenario: Entry with covers
- **WHEN** a verification entry lists `covers: [app-graph/mobile-notes#note-list/empty-list]`
- **THEN** the blueprint loads, and that scenario counts as covered by the entry's node

#### Scenario: Old blueprint
- **WHEN** a blueprint has no `covers:` anywhere
- **THEN** it validates and builds exactly as before

### Requirement: Trace report
`appgraph trace` SHALL take a blueprint and one or more spec folders, and SHALL report scenarios no entry covers, ids that match no scenario, and verification entries with no `covers:`, for the capabilities in scope.

#### Scenario: Uncovered scenario
- **WHEN** a scenario in scope is listed by no entry
- **THEN** the report names it under "uncovered"

#### Scenario: Unknown id
- **WHEN** an entry lists an id that matches no scenario in the given specs
- **THEN** the report names the id and the entry's node under "unknown"

#### Scenario: Entry without covers
- **WHEN** a verification entry has no `covers:`
- **THEN** the report lists its node under "no covers", as information only

### Requirement: Capability scope
The tool SHALL check only the capabilities named by `--capability` (repeatable), or else by a top-level `capabilities:` list in the blueprint, and SHALL refuse to run without either, so that scenarios of unrelated capabilities are never reported as uncovered.

#### Scenario: Scope from the blueprint
- **WHEN** the blueprint lists `capabilities: [app-graph/mobile-notes]` and no option is given
- **THEN** only that capability's scenarios are checked

#### Scenario: No scope
- **WHEN** neither is given
- **THEN** the command exits with an error that says how to name the scope

### Requirement: Exit status and formats
`appgraph trace` SHALL exit non-zero when any id is unknown, and with `--strict` also when any scenario is uncovered, and SHALL print text or, with `--format json`, a machine-readable report.

#### Scenario: Unknown id fails
- **WHEN** the report has an unknown id
- **THEN** the exit status is 1

#### Scenario: Uncovered only
- **WHEN** the report has uncovered scenarios and no unknown id
- **THEN** the exit status is 0, and 1 with `--strict`

### Requirement: Validate integration
`appgraph validate` SHALL, when given `--specs`, run the same check and add its findings to the validation output, and SHALL be unchanged when `--specs` is absent.

#### Scenario: With specs
- **WHEN** `appgraph validate graph.yaml --specs DIR` finds an unknown id
- **THEN** the id is listed with the other validation findings and the exit status is 1

#### Scenario: Without specs
- **WHEN** `--specs` is not given
- **THEN** no trace check runs
