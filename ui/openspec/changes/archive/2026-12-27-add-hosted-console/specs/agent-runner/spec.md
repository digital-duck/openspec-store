# Spec Delta

## MODIFIED Requirements

### Requirement: A conversation continues
The system SHALL keep the agent session of each repo, or of each change where changes have their own worktrees, so later messages continue it, also after an engine restart, and SHALL let the user start a new one. When the agent no longer has that session, the message SHALL be sent in a new agent session of the same conversation, and the conversation SHALL say that the agent does not remember what came before.

#### Scenario: Restart
- **WHEN** the engine restarts and the user sends a message
- **THEN** the agent continues the same conversation

#### Scenario: One turn at a time
- **WHEN** a turn is running for a repo whose changes have no worktrees of their own
- **THEN** a second one is not started

#### Scenario: Agent session missing
- **WHEN** the user sends a message in a conversation whose agent session is not on this machine, as after a move to another one
- **THEN** the message is answered in a new agent session, the notice is shown and logged, and the next message continues the new session

#### Scenario: Another failure
- **WHEN** a turn fails for any other reason
- **THEN** the failure is shown, the message is not sent again and the agent session is kept

### Requirement: Only local use
The engine SHALL accept requests only from this machine. It SHALL listen on a loopback address only, and SHALL refuse to start when configured with any other.

#### Scenario: Foreign host name
- **WHEN** a request arrives with a host name that is not loopback
- **THEN** it is rejected

#### Scenario: Address open to others
- **WHEN** the engine is started with `OPENSPEC_UI_BIND_HOST` set to `0.0.0.0` or to an address of the network
- **THEN** it does not start, and the message names the variable and says to publish the pages through a private network instead

#### Scenario: Loopback addresses
- **WHEN** the variable is not set, or is `127.0.0.1`, `localhost` or `::1`
- **THEN** the engine starts
