# spl-py/package-layout Specification

## Purpose

Defines that spl3 resolves code only from this repository's packages (never sibling checkouts) and reports the installed package version.

## Requirements

### Requirement: spl3 resolves code only from this repository
Importing `spl3` or its submodules SHALL NOT load code from directories outside this repository's installed packages, including sibling `SPL20` or `SPL30` checkouts.

#### Scenario: Sibling checkout present
- **WHEN** a `SPL20` directory exists next to this repository
- **THEN** no `spl3` module is resolved from it

#### Scenario: Adapter base types
- **WHEN** code imports `spl3.adapters.base` or `spl3.adapters.echo`
- **THEN** they resolve to this repository's `spl/adapters`

### Requirement: The reported version is the installed version
`spl3.__version__` SHALL equal the installed `spl-llm` version.

#### Scenario: Version check
- **WHEN** `spl3.__version__` is read in an installed environment
- **THEN** it equals the installed package version, not a hard-coded string
