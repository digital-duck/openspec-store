## MODIFIED Requirements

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

## REMOVED Requirements

### Requirement: Decisions are committed to git
**Reason**: There are no gates, runs or engine-recorded test evidence. **Migration**: Old decision files and database rows stay as history.

### Requirement: Database is an index, not the authority
**Reason**: There are no gates, runs or engine-recorded test evidence. **Migration**: Old decision files and database rows stay as history.

### Requirement: Run trace
**Reason**: There are no gates, runs or engine-recorded test evidence. **Migration**: Old decision files and database rows stay as history.

### Requirement: Evidence is recorded with decisions
**Reason**: There are no gates, runs or engine-recorded test evidence. **Migration**: Old decision files and database rows stay as history.
