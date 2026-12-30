# zinet/graph-loading Specification

## Purpose

Defines how a graph.yaml file is read into a graph and written back: which inputs are load errors, which problems are left to
validation, how imports merge, and what a dump/load round trip preserves. Tools in the ZiNets ecosystem rely on these rules.

## Requirements

### Requirement: Unreadable files are load errors
Reading a file that is missing, is not valid YAML, or whose top level is not a mapping SHALL fail as a load error that names the
file. The command-line tool SHALL report it on stderr and exit with status 2 and SHALL NOT print a traceback.

#### Scenario: Malformed YAML
- **WHEN** a user validates a file containing `primitives: [` followed by an unterminated list
- **THEN** the tool prints one error line naming the file and exits with status 2

#### Scenario: Top level is not a mapping
- **WHEN** a file contains only `[]`, `0` or `''`
- **THEN** loading fails with an error saying the top level must be a mapping

#### Scenario: Empty file
- **WHEN** a file is empty or contains only comments
- **THEN** it loads as a graph with no nodes

### Requirement: Common YAML spellings are accepted
Loading SHALL accept a `version` written as an unquoted number as if it were quoted, and SHALL treat a layer key with no value
(for example a bare `primitives:`) as an empty layer. Unsupported versions SHALL still be rejected.

#### Scenario: Unquoted version
- **WHEN** a file declares `version: 1.0` without quotes
- **THEN** it loads with version "1.0"

#### Scenario: Empty layer key
- **WHEN** a file has `primitives:` with nothing under it and a list of concepts
- **THEN** it loads, with no primitives

#### Scenario: Unsupported version
- **WHEN** a file declares `version: 2.0`
- **THEN** loading fails naming the unsupported version

### Requirement: Load errors do not echo file content
Error messages produced while loading SHALL describe where and what is wrong without repeating values taken from the file.

#### Scenario: Malformed imported file
- **WHEN** an imported file has an unknown key whose value is `hunter2`
- **THEN** the error names the file and the key but does not contain `hunter2`

### Requirement: Duplicate ids inside one file are reported by validation
Loading SHALL NOT fail because the same id appears more than once within a single file, whichever layers the nodes are in.
Validation SHALL report each such id as `duplicate_id`, so that validating the file exits with status 1.

#### Scenario: Same id twice in one file
- **WHEN** a user validates a file that defines node `a` twice
- **THEN** the report contains one `duplicate_id` error for `a` and the exit status is 1

#### Scenario: Orphan warnings are not repeated
- **WHEN** a duplicated id is also an orphan
- **THEN** the orphan warning for that id appears once

### Requirement: Duplicate ids across files are load errors
When imports are resolved, an id defined in two different files SHALL cause a load error naming both files.

#### Scenario: Same id in importer and imported file
- **WHEN** `main.yaml` imports `base.yaml` and both define node `a`
- **THEN** loading `main.yaml` fails and the message names `main.yaml` and `base.yaml`

### Requirement: A file imported more than once is merged once
When imports are resolved, a file reached through several import paths SHALL contribute its nodes exactly once, whether the
paths are spelled differently or reach it through different intermediate files.

#### Scenario: Diamond imports
- **WHEN** `A` imports `B` and `C`, and both `B` and `C` import `D`
- **THEN** loading `A` succeeds and contains the nodes of `D` once

#### Scenario: Import cycle
- **WHEN** `A` imports `B` and `B` imports `A`
- **THEN** loading fails with an import cycle error

### Requirement: Dump and load preserve the graph
Writing a graph to YAML and loading it back SHALL produce an equal graph, including `meta` values that are native to YAML such as
dates.

#### Scenario: Date in meta
- **WHEN** a node has `meta: {when: 2024-01-01}`, and the graph is written out and loaded again
- **THEN** `when` is still a date and the two graphs are equal

### Requirement: Repeated dependencies are warned about
Validation SHALL warn with `duplicate_dep` when a node lists the same dependency more than once. The warning SHALL NOT make the
graph invalid.

#### Scenario: Dependency listed twice
- **WHEN** a concept has `deps: [a, a]`
- **THEN** validation reports a `duplicate_dep` warning for that concept and no error

### Requirement: Applications are terminal
No node SHALL list an application among its dependencies, including another application. Validation SHALL report `layer_violation`
for each such dependency.

#### Scenario: Application depends on application
- **WHEN** application `y` lists application `x` in `deps`
- **THEN** validation reports a `layer_violation` error for `y`
