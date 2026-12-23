# openspec-reading Specification

## Purpose

Lets tools read the specs and changes of an OpenSpec root as data, so they agree on what the artifacts say.

## Requirements

### Requirement: Specs and changes are read from an OpenSpec root
Reading a root SHALL return each published capability and each active and archived change, with the presence and relative path of its explore notes, proposal, design, tasks and delta specs, its checked and total tasks, and the store id when the root is a store. Reading SHALL NOT modify files or run external commands.

#### Scenario: Change with only a proposal
- **WHEN** a change folder holds only `proposal.md`
- **THEN** it is returned with that document, zero tasks and no deltas

#### Scenario: Only exploration so far
- **WHEN** a change folder holds only `explore.md`
- **THEN** it is returned as a change with that document and zero tasks

#### Scenario: Archived change
- **WHEN** a change is under `changes/archive/<date>-<name>/`
- **THEN** it is returned as archived with that date and name

### Requirement: Unreadable artifacts are reported
An artifact that cannot be read SHALL produce a warning naming the file, and reading SHALL continue.

#### Scenario: Unreadable file
- **WHEN** one spec file cannot be read
- **THEN** the other artifacts are returned with a warning for that file
