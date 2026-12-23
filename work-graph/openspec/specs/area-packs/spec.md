# work-graph/area-packs Specification

## Purpose

Defines how area packs (the YAML vocabulary and processing rules behind each lifecycle) are named, loaded, overridden by a user's own packs, migrated from legacy names, and checked for consistency, so a workspace can mix areas safely.

## Requirements

### Requirement: Packs load by name or path
A pack SHALL load from a path ending in `.yaml` or `.yml`, or by name. By name, a pack in `<home>/custom/areas/`
SHALL win over the built-in pack of the same name. An unknown name SHALL raise an error that lists the available
areas.

#### Scenario: User pack overrides a built-in
- **WHEN** `<home>/custom/areas/develop.yaml` exists and the area `develop` is loaded by name
- **THEN** the user's file is loaded, not the packaged one

#### Scenario: Unknown area
- **WHEN** an area name matches no custom or built-in pack
- **THEN** loading raises `ValueError` naming the area and listing the available ones

### Requirement: Legacy names still load, once with a warning
The names `sdlc` and `design` SHALL load `develop`, `publishing` SHALL load `publish`, and `openspec` SHALL load `sdd`, unless the user has a
custom pack of that name. The first use of each legacy name in a process SHALL print one warning on stderr that
points to `workgraph utils migrate`.

#### Scenario: Old name
- **WHEN** a workspace says `area: sdlc`
- **THEN** the `develop` pack is used and one warning is printed, however many projects use the old name

#### Scenario: Former openspec pack
- **WHEN** a workspace says `area: openspec`
- **THEN** the `sdd` pack is used and one warning is printed

### Requirement: A pack may only reference its own stages
Every stage named in `next`, `flow_relations`, `expectations` and `classifiers` SHALL be a stage the pack defines.
`Area.load` SHALL raise on the first violation; `validate_pack` SHALL return every problem it finds and an empty
list when the pack loads.

#### Scenario: Unknown stage in an expectation
- **WHEN** an expectation names a stage the pack does not define
- **THEN** `Area.load` raises `ValueError` naming the pack and the stage, and `validate_pack` includes that problem in its list

### Requirement: Path classifiers tag artifacts with stages
`classify` SHALL return one stage per matching glob rule, de-duplicated and in rule order, matching
case-insensitively, and SHALL return the default rule's stage only when no other rule matched.

#### Scenario: Default stage
- **WHEN** a path matches no classifier glob and the pack has a default rule
- **THEN** the default rule's stage is returned
