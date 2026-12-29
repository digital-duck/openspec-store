# Spec Delta

## Purpose

Lets any client see and refresh the roadmap of a chosen repo through the engine.

## ADDED Requirements

### Requirement: Engine lists selectable repos
The engine SHALL list the registered OpenSpec stores and the configured target repo, marking the target repo as the default.

#### Scenario: List repos
- **WHEN** a client asks for the repo list
- **THEN** it receives the stores and the target repo, with the default marked

### Requirement: Reading a roadmap never writes
The engine SHALL return a repo's existing roadmap with its modification time, or state that none has been generated, without creating or changing files.

#### Scenario: Not yet generated
- **WHEN** a client reads a repo with no roadmap file
- **THEN** the response says it is not generated and no file is created

### Requirement: Documents of a change or spec can be read
The engine SHALL list every change in a roadmap, and return the markdown documents recorded for one change or spec, reading only `.md` files inside the repo's `openspec/` folder and writing nothing.

#### Scenario: Change documents
- **WHEN** a client asks for a change's documents
- **THEN** it receives each of its recorded documents with its text

#### Scenario: Draft spec
- **WHEN** a client asks for a spec that has no published file
- **THEN** it receives the delta specs that define it

#### Scenario: Document moved since the last refresh
- **WHEN** a recorded file no longer exists
- **THEN** the response marks that document as missing

### Requirement: A named snapshot can be saved
On request with a name, the engine SHALL save a snapshot of the current roadmap and return the saved file and the refreshed roadmap.

#### Scenario: Snapshot
- **WHEN** a client requests a snapshot named `mvp-1`
- **THEN** a dated snapshot is saved and its location is returned

#### Scenario: Refused name
- **WHEN** the name is invalid or a snapshot with it already exists today
- **THEN** the client receives the reason and existing snapshots are unchanged

### Requirement: Refresh generates or regenerates the roadmap
On request the engine SHALL generate the roadmap, replacing any existing one, and return the new content.

#### Scenario: Refresh
- **WHEN** a client refreshes a repo, with or without an existing file
- **THEN** the file reflects the current artifacts and is returned

#### Scenario: Generation fails
- **WHEN** the repo is invalid, the plan file is invalid, or the roadmap tool is unavailable
- **THEN** the client receives an error with the reason and any earlier roadmap is unchanged
