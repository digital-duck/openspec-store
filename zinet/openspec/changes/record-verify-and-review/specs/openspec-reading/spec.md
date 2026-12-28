## MODIFIED Requirements

### Requirement: Specs and changes are read from an OpenSpec root
Reading a root SHALL return each published capability and each active and archived change, with the presence and relative path of its explore notes, proposal, security assessment, design, tasks, verify, review and delta specs, its checked and total tasks, and the store id when the root is a store. Task counts SHALL come from the tasks alone. Reading SHALL NOT modify files or run external commands.

#### Scenario: Change with only a proposal
- **WHEN** a change folder holds only `proposal.md`
- **THEN** it is returned with that document, zero tasks and no deltas

#### Scenario: Only exploration so far
- **WHEN** a change folder holds only `explore.md`
- **THEN** it is returned as a change with that document and zero tasks

#### Scenario: Archived change
- **WHEN** a change is under `changes/archive/<date>-<name>/`
- **THEN** it is returned as archived with that date and name

#### Scenario: Security, verify and review documents
- **WHEN** a change folder holds `security.md`, `tasks.md`, `verify.md` and `review.md`, with checkboxes in all four
- **THEN** all four documents are returned and only the boxes in `tasks.md` are counted
