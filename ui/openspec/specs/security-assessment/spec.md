# security-assessment Specification

## Purpose

Writes down a change's security risks before the code, scores them, names who reviewed them, and keeps serious ones findable as changes of their own.

## Requirements

### Requirement: A change gets a security assessment without requiring one
For a change of the schema the agent SHALL write `security.md` after the proposal and before the tasks, unless the developer says not to; the schema SHALL order it before `tasks`, so that proposing a change writes it. Applying and archiving SHALL NOT require it, and nothing SHALL wait for it.

#### Scenario: Planned change
- **WHEN** the agent plans a change
- **THEN** it writes `security.md` before the task list

#### Scenario: Nothing security-relevant
- **WHEN** the agent finds no security-relevant risk
- **THEN** the document says what was considered and that no risk was found

#### Scenario: Left out
- **WHEN** a change has no `security.md`
- **THEN** it can be applied and archived

### Requirement: Risks are scored and accountable
Each risk SHALL have a score of Critical, High, Medium or Low and say what is affected. The document SHALL name the agent and model that assessed, and have a place for the reviewing person's name and role, which the agent SHALL fill only with a name it was given.

#### Scenario: Not yet reviewed
- **WHEN** no person has reviewed the assessment
- **THEN** the reviewer's place is empty

#### Scenario: Reviewed by security staff
- **WHEN** the developer says who reviewed it
- **THEN** that name and role are recorded

### Requirement: A High or Critical risk gets its own change
For each High or Critical risk the agent SHALL create a change named `security-<topic>`, link it from `security.md`, and tell the developer. A security change SHALL NOT create a further change for the risk it exists to address.

#### Scenario: High risk found
- **WHEN** an assessment scores a risk High
- **THEN** a `security-<topic>` change exists and the assessment links it

#### Scenario: Medium risk
- **WHEN** a risk is scored Medium or Low
- **THEN** no change is created for it

#### Scenario: Inside the security change
- **WHEN** the security change's own assessment lists the risk it addresses
- **THEN** no other change is created for it
