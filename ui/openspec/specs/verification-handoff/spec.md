# verification-handoff Specification

## Purpose

Hands the checks that need a person from the agent to the developer, keeps what was found with the change, and records the developer's sign-off.

## Requirements

### Requirement: A change can carry a verify document
A change of the schema SHALL be able to hold a `verify.md`, and SHALL be complete for applying and archiving without one. It is for checks that need a person; automated tests SHALL NOT be moved into it.

#### Scenario: Nothing for a person
- **WHEN** every task of a change can be done and verified by the agent
- **THEN** no `verify.md` is written

#### Scenario: A task needs a person
- **WHEN** the agent has done what it can and what remains needs the developer
- **THEN** it writes `verify.md` in the change's folder and says so

#### Scenario: Archived
- **WHEN** a change with a `verify.md` is archived
- **THEN** the document is in the archived folder with the other documents

### Requirement: The verify document says what to check and what was found
The document SHALL name the tasks it covers, why a person is needed, costs and side effects, preparation, steps each with its expected result, what counts as failure, and clean-up. It SHALL have a place for the result: who, when, which commit, each check's outcome, what was not checked, and the developer's verdict on the change.

#### Scenario: A new document
- **WHEN** the agent writes `verify.md`
- **THEN** every check is unticked and the result and verdict are empty

#### Scenario: The agent does not judge for the developer
- **WHEN** the developer has not reported an outcome
- **THEN** the agent does not tick the check or fill in the result or verdict

### Requirement: The developer signs off the verify document
The Console SHALL offer Sign off above a `verify.md`, SHALL record it only on the developer's action, with who, when and a fingerprint of the text, and SHALL show when the text changed afterwards. Nothing SHALL wait for it.

#### Scenario: Sign off
- **WHEN** the developer clicks Sign off
- **THEN** an approved entry for the change's `verify` document is added

#### Scenario: Edited after sign-off
- **WHEN** the document changes afterwards
- **THEN** the page says it changed since it was signed off and offers Sign off again

#### Scenario: Unsigned
- **WHEN** a change with an unsigned `verify.md` is archived
- **THEN** it is archived
