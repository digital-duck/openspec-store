## ADDED Requirements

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

## MODIFIED Requirements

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
