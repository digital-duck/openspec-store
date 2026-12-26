# tasks-graph Specification

## Purpose

Turns a blueprint change into an ordered, hierarchical task plan, so the work list follows from the component spec instead of being written separately.

## Requirements

### Requirement: Blueprint patch in the change
A change SHALL hold its blueprint patch under `blueprint/` in the change folder, as complete `*.graph.yaml` files laid out like the app's blueprint folder, and the tool SHALL treat each as the new version of the file at the same relative path.

#### Scenario: Changed file
- **WHEN** `blueprint/backend/files.graph.yaml` exists and the app's blueprint has `backend/files.graph.yaml`
- **THEN** the tool compares the two to find changed nodes

#### Scenario: New file
- **WHEN** a patch file has no counterpart in the app's blueprint
- **THEN** every node in it counts as added

### Requirement: One task per touched node
`appgraph tasks` SHALL write `blueprint/tasks.graph.yaml` with one generated task for each node that the patch adds, changes (its spec, interface, verification or edges differ) or removes, and none for untouched nodes.

#### Scenario: Changed node
- **WHEN** a node's `spec.interface` differs between base and patch
- **THEN** one task exists for it, naming the node and the files it owns

#### Scenario: Untouched node
- **WHEN** a node is identical in base and patch
- **THEN** no task exists for it

#### Scenario: Removed node
- **WHEN** a node is in the base but not in the patch
- **THEN** a removal task exists for it

### Requirement: Build order
Generated tasks SHALL depend on each other the way their nodes do, so that the plan's order is the blueprint's build order restricted to the touched nodes, and the plan SHALL load as a graph without cycles.

#### Scenario: Dependency order
- **WHEN** a touched node needs another touched node
- **THEN** the second's task comes first in the plan's order

#### Scenario: Plan validates
- **WHEN** `appgraph validate blueprint/tasks.graph.yaml` runs on a generated plan
- **THEN** it passes

### Requirement: Tests and coverage on each task
Each generated task SHALL carry the node's test files and the scenario ids its verification entry covers, so the task states how it is known to be done.

#### Scenario: Task with tests
- **WHEN** the node has a verification entry with `tests: tests/test_files.py` and `covers: [...]`
- **THEN** the task lists that file and those ids

#### Scenario: Node without tests
- **WHEN** the node has no verification entry
- **THEN** the task is marked as having no test, and the command prints a warning

### Requirement: Manual tasks survive
The plan SHALL allow hand-written tasks, marked as manual, with their own dependencies; regenerating SHALL replace only generated tasks and SHALL keep every manual task as written.

#### Scenario: Regenerate
- **WHEN** the command runs again after the patch changed
- **THEN** generated tasks reflect the new patch and manual tasks are unchanged

#### Scenario: Dependency on a removed task
- **WHEN** a manual task depends on a generated task that no longer exists
- **THEN** the command reports the broken dependency and exits non-zero without writing

### Requirement: Read-only on everything else
The command SHALL write only `blueprint/tasks.graph.yaml` and SHALL NOT change the patch, the app's blueprint, `tasks.md` or any OpenSpec file.

#### Scenario: Output location
- **WHEN** the command succeeds
- **THEN** the only file created or modified is `tasks.graph.yaml` in the change's `blueprint/` folder
