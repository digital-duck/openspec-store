# Spec Delta

## ADDED Requirements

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
