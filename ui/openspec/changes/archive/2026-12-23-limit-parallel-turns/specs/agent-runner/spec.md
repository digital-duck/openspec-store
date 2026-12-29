## ADDED Requirements

### Requirement: Running turns are limited
The system SHALL run at most a configured number of turns at once across all repos, 3 by default and at least 1. A turn waiting for an answer counts as running. A further turn SHALL be refused, not queued, and the refusal SHALL name the repos with running turns and say which are waiting for an answer.

#### Scenario: Over the limit
- **WHEN** as many turns as the limit are running and the user sends a message for another repo
- **THEN** no agent is started, nothing is logged as sent and the user is told which repos are busy

#### Scenario: A slot frees
- **WHEN** one of those turns ends or is stopped
- **THEN** a new turn can start

#### Scenario: Sent at the same moment
- **WHEN** two turns are sent together with one slot free
- **THEN** exactly one starts

### Requirement: One turn per code folder
The system SHALL NOT start a turn while another runs in the same code folder, or in a folder containing it or inside it, whatever repo name it was registered under.

#### Scenario: Two names for one folder
- **WHEN** a turn is running and the user sends a message to another repo entry for that folder
- **THEN** it is refused, naming the repo that is using the folder
