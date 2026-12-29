# app-packaging Specification

## Purpose

How the Console is installed from the package index, how its database is created and updated, and what a start checks, so a user needs no clone of the repository.

## Requirements

### Requirement: The Console installs and runs from the package alone
A package installed from the index SHALL contain everything the command needs: the database migrations and the Streamlit pages with their dependencies. It SHALL NOT need a clone of the repository to create the database or to start.

#### Scenario: Fresh install
- **WHEN** the package is installed into an empty environment and `openspec-console migrate` is run
- **THEN** the database at `OPENSPEC_UI_DATABASE_URL` has the current schema

#### Scenario: Pages without an extra
- **WHEN** only `pip install openspec-console` was run
- **THEN** `openspec-console ui` starts the pages

#### Scenario: The old extra
- **WHEN** `pip install 'openspec-console[ui]'` is run
- **THEN** it installs without error

### Requirement: Migrating is a command
`openspec-console migrate` SHALL create the database if it is missing and bring its schema to the current version, and SHALL say what it did. It SHALL change nothing else and SHALL be safe to run again.

#### Scenario: New database
- **WHEN** the database does not exist
- **THEN** the folder and file are created and the schema is current

#### Scenario: Old database
- **WHEN** the schema is older
- **THEN** it is upgraded and existing rows are kept

#### Scenario: Already current
- **WHEN** the schema is current
- **THEN** the command says so and changes nothing

### Requirement: Start refuses a database that is not current
`openspec-console serve` SHALL check the schema before it listens, and SHALL stop with a message that names `openspec-console migrate` when the database has no schema or an older one. It SHALL NOT migrate on its own.

#### Scenario: No schema
- **WHEN** the database is empty and `serve` is started
- **THEN** it stops and says to run `openspec-console migrate`

#### Scenario: Older schema
- **WHEN** the schema is older than the code
- **THEN** it stops with the same message

#### Scenario: Current schema
- **WHEN** the schema is current
- **THEN** the engine starts as before
