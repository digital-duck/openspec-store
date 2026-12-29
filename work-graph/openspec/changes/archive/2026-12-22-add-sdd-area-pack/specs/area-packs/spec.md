# Spec Delta

## MODIFIED Requirements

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
