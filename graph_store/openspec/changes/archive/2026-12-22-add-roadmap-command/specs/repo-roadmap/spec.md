# Spec Delta

## Purpose

Produces the roadmap file of a repo using OpenSpec, wherever that repo's specs and changes are kept.

## ADDED Requirements

### Requirement: Repo can be named by store id or path
The command SHALL accept `--repo` as a registered store id or a directory path, and SHALL write `openspec/roadmap.graph.yaml` in the OpenSpec root that holds that repo's specs and changes.

#### Scenario: Store id
- **WHEN** `--repo` is a registered store id
- **THEN** the file is written in that store's `openspec/` folder

#### Scenario: Code repo that points to a store
- **WHEN** `--repo` is a path whose OpenSpec configuration points to a store
- **THEN** the same file is written as for the store id, and nothing is written in the code repo

#### Scenario: Not an OpenSpec repo
- **WHEN** `--repo` resolves to no OpenSpec root
- **THEN** the command exits non-zero with a message and creates nothing

### Requirement: Failed generation keeps the previous file
When the roadmap cannot be built, the command SHALL exit non-zero naming the problem and SHALL leave any existing file unchanged.

#### Scenario: Invalid plan
- **WHEN** `milestones.yaml` is invalid
- **THEN** the error is printed and the old roadmap remains

### Requirement: Root location can be queried without writing
With `--print-path`, the command SHALL print the roadmap file's path and SHALL NOT create or modify any file.

#### Scenario: Query before first generation
- **WHEN** `--print-path` is used on a repo with no roadmap file
- **THEN** the path is printed and the file still does not exist
