# openspec-roadmap Specification

## Purpose

Adds milestones and progress to OpenSpec artifacts and expresses them as one graph of a repo's plan.

## Requirements

### Requirement: Milestones come from the plan file
Milestones SHALL be read from `openspec/milestones.yaml` when present, in order, never modifying it. Each has an id, optional goal and target date, and `must` and `optional` items; an item is a change name with an optional size S, M or L.

#### Scenario: No plan file
- **WHEN** there is no `milestones.yaml`
- **THEN** there are no milestones and every change is unassigned

#### Scenario: Planned item
- **WHEN** an item names no existing change
- **THEN** it appears with state `planned`

#### Scenario: Invalid plan
- **WHEN** the file is unparseable, repeats a milestone id or an item, or has another size
- **THEN** building fails with an error naming the problem

### Requirement: Changes and specs have a state
A change SHALL be `archived`, else `complete` when it has tasks and all are checked, else `active`. A spec SHALL be `published` when it has a main spec and `draft` when it exists only in unarchived changes, and SHALL name the unarchived changes modifying it.

#### Scenario: All tasks checked but not archived
- **WHEN** an unarchived change has all tasks checked
- **THEN** its state is `complete`

#### Scenario: Capability only in a change
- **WHEN** a capability appears only in an unarchived change
- **THEN** its state is `draft`

### Requirement: Progress counts archived work
Each milestone SHALL report done and total counts for `must` and `optional` items separately, and not-done items by size including unsized. An item is done only when its change is archived.

#### Scenario: Complete but not archived
- **WHEN** a `must` item's change is `complete`
- **THEN** it counts as not done

### Requirement: Roadmap is a valid graph that references the artifacts
The roadmap SHALL be a graph.yaml graph linking milestones to changes, specs to changes and changes to their documents, each document and published spec carrying its path relative to `openspec/`. Unchanged inputs SHALL give identical text.

#### Scenario: Validation
- **WHEN** a generated roadmap is validated without optional checks
- **THEN** there are no errors

#### Scenario: Built twice
- **WHEN** the roadmap is built twice from the same files
- **THEN** the text is identical

### Requirement: A roadmap can be loaded as plain data
Loading a roadmap file SHALL return milestones with their items resolved to state, tasks and size, specs with their changes, and unassigned changes, so a user interface computes nothing.

#### Scenario: Load for display
- **WHEN** a roadmap with a planned item is loaded
- **THEN** the item appears under its milestone as planned
