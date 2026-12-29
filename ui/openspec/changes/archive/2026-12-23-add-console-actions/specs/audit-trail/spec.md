## ADDED Requirements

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
The user SHALL be able to approve a proposal, design, spec delta or task list, one at a time, the entry recording a fingerprint of that document. There SHALL be no approval of a whole change or of several documents at once, and nothing SHALL require one.

#### Scenario: Approve a document
- **WHEN** the user clicks Approve above the proposal
- **THEN** an approved entry for that change and document is added

#### Scenario: Edited afterwards
- **WHEN** an approved document changes
- **THEN** the page shows that it changed since approval

#### Scenario: Several documents
- **WHEN** a change has four documents
- **THEN** each is approved on its own or not at all
