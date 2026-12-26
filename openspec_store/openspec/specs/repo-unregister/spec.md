# repo-unregister Specification

## Purpose

TBD - created by archiving change add-register-remove. Update Purpose after archive.

## Requirements

### Requirement: A store can be removed by id
`register --id <store-id> --remove` SHALL unregister the store from OpenSpec and drop it from the store registry, the README table and the recorded code locations. It SHALL NOT commit anything.

#### Scenario: Removing a store
- **WHEN** a store in the checkout is removed
- **THEN** OpenSpec no longer lists it, and the registry, README table and locations no longer name it
- **AND** other stores are unchanged

#### Scenario: Not registered on this machine
- **WHEN** the store folder is in the checkout but OpenSpec does not list the id
- **THEN** the store is still removed

### Requirement: Removal archives and never deletes
The store folder SHALL be moved to `ARCHIVE/<YYYY-MM-DD>-<id>/` in the checkout with all its files, together with a copy of its registry entry. The archived copy SHALL NOT record a local path.

#### Scenario: Content kept
- **WHEN** a store with specs, changes and untracked files is removed
- **THEN** every file is present under the archive folder

#### Scenario: Archive folder taken
- **WHEN** the archive folder for that date and id already exists
- **THEN** the command fails and changes nothing

### Requirement: Unsafe removals are refused
Removal SHALL fail, changing nothing, when the request cannot be carried out safely.

#### Scenario: Unknown store
- **WHEN** the id has no store folder in the checkout
- **THEN** the command fails

#### Scenario: The tooling store
- **WHEN** the id is `openspec-store`
- **THEN** the command fails

#### Scenario: Registered elsewhere
- **WHEN** OpenSpec lists the id at a folder other than the one in the checkout
- **THEN** the command fails

#### Scenario: Conflicting arguments
- **WHEN** `--remove` is given without `--id`, or with a repo, `--status` or `--notes`
- **THEN** the command fails

### Requirement: The code repo's config is restored
When the recorded code repo points at the removed store, its `openspec/config.yaml` SHALL be replaced by the store's config without a `store:` line. Otherwise the repo SHALL be left untouched, the command SHALL say why, and the removal SHALL still succeed.

#### Scenario: Pointer replaced
- **WHEN** the recorded repo's `store:` line names the removed store
- **THEN** its config carries the store's context and rules and no `store:` line
- **AND** no specs or changes are copied into the repo

#### Scenario: Repo unavailable
- **WHEN** no location is recorded, or the folder is missing
- **THEN** the store is archived and a warning says the config was not restored

#### Scenario: Repo points elsewhere
- **WHEN** the repo's config has no `store:` line or names another store
- **THEN** the config is not changed

### Requirement: Removal can be previewed
With `--dry-run`, removal SHALL print the archive target and the config that would be restored, and change nothing.

#### Scenario: Dry run
- **WHEN** removal runs with `--dry-run`
- **THEN** no file or OpenSpec registration changes

### Requirement: Search follows the set of stores
The search page SHALL rebuild its graph when a store has been added to or removed from the checkout since the last build. Archived stores SHALL NOT appear in it.

#### Scenario: Store removed
- **WHEN** a store is removed and the search page is opened or reloaded
- **THEN** its specs and changes are no longer listed
