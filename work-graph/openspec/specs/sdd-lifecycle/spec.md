# sdd-lifecycle Specification

## Purpose

Defines the spec-driven development lifecycle and where each artifact of a change sits in it.

## Requirements

### Requirement: Spec-driven lifecycle stages
The `sdd` pack SHALL define the stages explore, plan, design, build, verify and archive, in that order, with archive leading back to plan.

#### Scenario: Artifacts are placed by kind
- **WHEN** a change has a proposal, a design and a task list
- **THEN** they are tagged plan, design and build

#### Scenario: Archived change
- **WHEN** a change is archived
- **THEN** its artifacts are tagged archive

### Requirement: OpenSpec layouts use the sdd pack
A source with an OpenSpec layout and no area given SHALL use `sdd`.

#### Scenario: Automatic choice
- **WHEN** a folder with `openspec/changes/` is built without naming an area
- **THEN** its area is `sdd`

### Requirement: Exploration notes are optional
An `explore.md` in a change folder SHALL be indexed in the explore stage as part of that change, and its absence SHALL NOT be reported as a gap.

#### Scenario: Only exploration so far
- **WHEN** a change folder holds only `explore.md`
- **THEN** the change appears, in the explore stage

#### Scenario: No exploration notes
- **WHEN** a change has a proposal and no `explore.md`
- **THEN** no gap is reported for it
