# graph-store-alias Specification

## Purpose

TBD - created by archiving change add-graph-store-shim. Update Purpose after archive.

## Requirements

### Requirement: The graph-store command runs openspec-store
The package SHALL provide a `graph-store` command that behaves exactly like `openspec-store` for every subcommand and option: the same standard output, the same files written and the same exit code.

#### Scenario: Same result
- **WHEN** `graph-store locations --json` and `openspec-store locations --json` run against the same checkout
- **THEN** their standard output is identical and their exit codes are equal

#### Scenario: Failure passes through
- **WHEN** `graph-store register` fails with a usage error
- **THEN** the exit code is the one `openspec-store register` gives for the same input

### Requirement: The old command says it is deprecated
Each run of `graph-store` SHALL print one line to standard error that says the command is deprecated and names `openspec-store` as its replacement, and SHALL print nothing extra to standard output.

#### Scenario: Notice on stderr
- **WHEN** `graph-store --version` runs
- **THEN** standard error holds the deprecation line and standard output holds only the version

#### Scenario: Pipes stay clean
- **WHEN** `graph-store roadmap --repo <id> --print-path` output is read by another program
- **THEN** it receives only the path

### Requirement: Help and usage name the new command
Help and usage text of the alias SHALL show `openspec-store` as the command name.

#### Scenario: Help
- **WHEN** `graph-store --help` runs
- **THEN** the usage line starts with `openspec-store`

### Requirement: Status reports what is left of the old tooling
`openspec-store status` SHALL report when the old `graph-store` package is installed or a `graph-store` skill is installed in the Claude skills folder, with the command that removes each. It SHALL NOT remove either. `install-skill` SHALL NOT change a `graph-store` skill.

#### Scenario: Old package installed
- **WHEN** the old `graph-store` package is installed
- **THEN** `status` says so and prints `pip uninstall graph-store`

#### Scenario: Old skill installed
- **WHEN** `<skills folder>/graph-store` exists
- **THEN** `status` says so and prints the command that removes it

#### Scenario: Nothing left
- **WHEN** neither is present
- **THEN** `status` prints no migration line

#### Scenario: Install leaves the old skill alone
- **WHEN** `install-skill` runs while `<skills folder>/graph-store` exists
- **THEN** that entry is unchanged
