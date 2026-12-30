# audit-trail Specification

## Purpose

Produces a trustworthy, reviewable record of who decided what and what the agent did, with git as the source of truth and the database as an index that can be rebuilt.

## Requirements

### Requirement: Honest trace scope
The system SHALL NOT present the log as the agent's internal reasoning, and SHALL label it as agent messages and actions.

#### Scenario: Trace labelling
- **WHEN** a log is returned
- **THEN** it identifies its content as messages and actions, with no field implying hidden reasoning

### Requirement: Portable storage layer
The system SHALL access persistent state only through a repository interface and SHALL NOT depend on database-engine-specific behavior, so the storage backend can be replaced by configuration.

#### Scenario: Backend chosen by configuration
- **WHEN** the database URL setting changes to another supported engine
- **THEN** the engine works without code changes beyond running migrations

#### Scenario: Records carry ownership
- **WHEN** a session or event is stored
- **THEN** it includes a user identifier and a workspace identifier

### Requirement: Sessions are logged passively
The system SHALL record each message, agent action and permission answer with repo, session, user, workspace and UTC time, and SHALL NOT block work to do so.

#### Scenario: Order
- **WHEN** a client reads a session's log
- **THEN** events appear in the order they happened

#### Scenario: Logging fails
- **WHEN** an event cannot be stored
- **THEN** the turn continues and the user is warned

### Requirement: Cost of each turn is recorded
The system SHALL record with each turn the selected change, the phase it was sent in, its duration and the token counts the agent reports, keeping input, output and cache counts separate and leaving them empty when none are reported.

#### Scenario: Reported
- **WHEN** a turn ends with usage figures
- **THEN** they are stored with the turn, its change and its phase

#### Scenario: Not reported
- **WHEN** the runner gives no figures
- **THEN** the turn is stored without them

### Requirement: The log has a fixed default place
Unless configured otherwise, the database SHALL be `~/openspec/data/openspec-ui/openspec-ui.sqlite3`, independent of the folder the engine is started from.

#### Scenario: Started elsewhere
- **WHEN** the engine is started from two different folders with no database setting
- **THEN** both use the same database and show the same log

#### Scenario: Configured
- **WHEN** a database URL is set
- **THEN** that database is used instead

### Requirement: Decisions are kept in one file
The system SHALL keep decisions in `openspec/decisions.yaml` of the repo's OpenSpec root, each with an id, change, stage, who asked, status and, once resolved, the user, UTC time and any comment or answer. A missing file SHALL mean there are no decisions.

#### Scenario: No file
- **WHEN** a repo has no decisions file
- **THEN** everything works and no decisions are shown

#### Scenario: Resolved entries stay
- **WHEN** a further decision is made about the same change and stage
- **THEN** a new entry is added and earlier resolved entries are unchanged

#### Scenario: Invalid file
- **WHEN** the file cannot be read as decisions
- **THEN** the reason is shown and the file is not overwritten

#### Scenario: Without the database
- **WHEN** the database is lost
- **THEN** all decisions are still shown, read from the file

### Requirement: Approval is optional and per document
The user SHALL be able to approve a proposal, design, spec delta, task list, security assessment, verify document or review, one at a time, the entry recording a fingerprint of that document. There SHALL be no approval of a whole change or of several documents at once, and nothing SHALL require one.

#### Scenario: Approve a document
- **WHEN** the user clicks Approve above the proposal
- **THEN** an approved entry for that change and document is added

#### Scenario: Edited afterwards
- **WHEN** an approved document changes
- **THEN** the page shows that it changed since approval

#### Scenario: Several documents
- **WHEN** a change has four documents
- **THEN** each is approved on its own or not at all

### Requirement: Writers of decisions take turns
The system SHALL let only one writer at a time change a decisions file: the first gets it and the others wait for its release. It SHALL be held only while the file is read and written, never while a question waits for its answer. A writer that cannot get it in reasonable time SHALL fail with a message and change nothing.

#### Scenario: Two at once
- **WHEN** two engine processes add a decision to the same file at the same moment
- **THEN** both entries are in the file

#### Scenario: A question is open
- **WHEN** a question of the agent is pending in one change
- **THEN** decisions of other changes can still be recorded

#### Scenario: A writer crashed
- **WHEN** a process ended while it held the lock
- **THEN** the next writer is not blocked

### Requirement: An approval names who gave it
A new approval SHALL record the configured user id, or, when none is configured, the git user name of the store's checkout. It SHALL record `local` only when neither exists. Existing entries SHALL NOT be rewritten.

#### Scenario: Git name
- **WHEN** no user id is configured and git has a user name
- **THEN** the approval records that name

#### Scenario: Configured id
- **WHEN** a user id is configured
- **THEN** the approval records it

#### Scenario: Neither
- **WHEN** neither is available
- **THEN** the approval records `local`
