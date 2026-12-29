## MODIFIED Requirements

### Requirement: Headless agent execution
The system SHALL run Claude Code without a terminal and expose its output as typed events (message, tool call, file edit, question, permission request, error, finished).

#### Scenario: Events are streamed
- **WHEN** the agent produces output during a turn
- **THEN** each item is exposed as a typed event in order, while the turn is still running

#### Scenario: Malformed output
- **WHEN** the agent emits output that cannot be parsed
- **THEN** the system records an error event with the raw text and does not crash

### Requirement: Single runner interface
The system SHALL reach the agent only through one runner interface so that the agent implementation can be replaced without changing the console or the log.

#### Scenario: Fake runner in tests
- **WHEN** the engine is configured with a scripted fake runner
- **THEN** chat, permissions and logging work without invoking Claude Code

## REMOVED Requirements

### Requirement: Isolated workspace per run
**Reason**: Runs and stages no longer exist; the agent works as it does in the terminal. **Migration**: Use git to isolate or undo work; ask the agent to run tests; stop a turn from the chat.

### Requirement: OpenSpec status drives stage progress
**Reason**: Runs and stages no longer exist; the agent works as it does in the terminal. **Migration**: Use git to isolate or undo work; ask the agent to run tests; stop a turn from the chat.

### Requirement: Local test execution
**Reason**: Runs and stages no longer exist; the agent works as it does in the terminal. **Migration**: Use git to isolate or undo work; ask the agent to run tests; stop a turn from the chat.

### Requirement: Run can be cancelled
**Reason**: Runs and stages no longer exist; the agent works as it does in the terminal. **Migration**: Use git to isolate or undo work; ask the agent to run tests; stop a turn from the chat.
