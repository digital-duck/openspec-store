# repo-locations Specification

## Purpose

Records which local folder holds the code of each OpenSpec store, so tools can go from a store id to the code.

## Requirements

### Requirement: Register accepts a folder or a URL
`register` SHALL accept a local folder or a git URL. A URL SHALL be cloned into `<folder>/<repo-name>` and that clone registered, where `<folder>` is `OPENSPEC_UI_WORKTREE_DIR`, or `~/openspec/worktree` when it is not set.

#### Scenario: Local folder
- **WHEN** a local folder is registered
- **THEN** its path is recorded for the store

#### Scenario: URL
- **WHEN** a git URL is registered
- **THEN** it is cloned under the default folder and the clone's path is recorded

#### Scenario: Folder set by the user
- **WHEN** `OPENSPEC_UI_WORKTREE_DIR` is set and a git URL is registered
- **THEN** it is cloned under that folder

#### Scenario: Folder already there
- **WHEN** the target clone folder exists and is a clone of the same URL
- **THEN** it is used without cloning again

#### Scenario: Folder taken
- **WHEN** the target folder exists and is not a clone of that URL
- **THEN** the command fails and changes nothing

### Requirement: Locations are local to the machine
Code locations SHALL be stored outside version control, and no credentials from a URL SHALL be recorded.

#### Scenario: Shared registry unchanged by paths
- **WHEN** a repo is registered
- **THEN** no local path appears in `store.registry.yaml` or the README

#### Scenario: URL with credentials
- **WHEN** a URL carrying a user or token is registered
- **THEN** the recorded URL omits them

### Requirement: Registered repos can gain a location
Registering a repo that already points at its store SHALL record its location in the checkout that holds the store, and change nothing else. Naming another checkout SHALL be refused.

#### Scenario: Already registered
- **WHEN** an already registered repo with nothing to migrate is registered again
- **THEN** its location is recorded and the command succeeds

#### Scenario: Held by a checkout that is not the default
- **WHEN** the repo's store is in checkout B, the default is checkout A, and no checkout is named
- **THEN** the location is recorded in checkout B

#### Scenario: Another checkout named
- **WHEN** the repo's store is in checkout B and checkout A is named
- **THEN** the command fails, names checkout B, and records nothing

### Requirement: Stores and locations can be listed
A command SHALL list each store with its store folder, code location and URL, readable by people and as JSON, without writing.

#### Scenario: Listing
- **WHEN** locations are listed
- **THEN** every registered store appears, with an empty location where none is recorded

#### Scenario: Moved folder
- **WHEN** a recorded folder no longer exists
- **THEN** it is listed as missing

#### Scenario: Dry run
- **WHEN** register runs with `--dry-run`
- **THEN** nothing is cloned or recorded
