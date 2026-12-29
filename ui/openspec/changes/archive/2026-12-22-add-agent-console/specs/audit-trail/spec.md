## ADDED Requirements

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
Unless configured otherwise, the database SHALL be `~/openspec/openspec-ui.sqlite3`, independent of the folder the engine is started from.

#### Scenario: Started elsewhere
- **WHEN** the engine is started from two different folders with no database setting
- **THEN** both use the same database and show the same log

#### Scenario: Configured
- **WHEN** a database URL is set
- **THEN** that database is used instead
