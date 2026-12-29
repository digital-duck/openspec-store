## ADDED Requirements

### Requirement: The agent works in the repo and its store
The system SHALL run the agent in the repo's own folder, with access to its OpenSpec store, using the user's own Claude Code skills, instructions and settings.

#### Scenario: Store outside the repo
- **WHEN** the repo points at a store
- **THEN** the agent reads and writes the change there

#### Scenario: Skills
- **WHEN** a skill command is sent
- **THEN** the skill runs as it does in the terminal

### Requirement: Subscription sign-in is used
The system SHALL run the agent on the user's Claude Code sign-in and SHALL NOT switch to API-key billing on its own.

#### Scenario: API key in the environment
- **WHEN** an API key variable is set where the engine starts
- **THEN** it is not passed to the agent

#### Scenario: Not signed in
- **WHEN** Claude Code is not signed in
- **THEN** the user is told to sign in and no turn starts

### Requirement: The way the agent is run is configurable
The system SHALL run the agent through `claude -p` by default, or through the Claude Agent SDK when configured, and the Console SHALL behave the same with either. The Agent SDK SHALL NOT be required unless the user selects it.

#### Scenario: Default
- **WHEN** no runner is configured and the Agent SDK is not installed
- **THEN** the Console works using `claude -p`

#### Scenario: Agent SDK selected but missing
- **WHEN** the Agent SDK is selected and not installed
- **THEN** no turn starts and the user is told what to install or set

#### Scenario: Unsupported by the selected runner
- **WHEN** the selected runner cannot provide a feature
- **THEN** the page says so and names the setting, instead of failing silently

### Requirement: Permission requests wait for the user
A tool call that the user's settings do not already allow SHALL wait for the user's answer, and SHALL NOT run without one, unless the user has turned on Accept All for that conversation. Accept All SHALL be off by default, SHALL end with the conversation or an engine restart, SHALL NOT answer the agent's questions, and each call it accepts SHALL be logged. It SHALL NOT answer a request that looks destructive (deleting files or data, discarding or overwriting history); that one waits.

#### Scenario: Deny
- **WHEN** the user denies a request
- **THEN** the tool does not run and the agent is told

#### Scenario: No bypass
- **WHEN** any session runs
- **THEN** permission checks are never switched off by the system on its own

#### Scenario: Accept All
- **WHEN** the user turns on Accept All while a request is waiting
- **THEN** that request and later ones run without asking, and questions still wait

#### Scenario: Destructive call with Accept All
- **WHEN** Accept All is on and the agent asks to run `rm` or an SQL delete
- **THEN** the call waits for the user and the prompt says why

### Requirement: A conversation continues
The system SHALL keep the agent session of each repo, so later messages continue it, also after an engine restart, and SHALL let the user start a new one.

#### Scenario: Restart
- **WHEN** the engine restarts and the user sends a message
- **THEN** the agent continues the same conversation

#### Scenario: One turn at a time
- **WHEN** a turn is running for a repo
- **THEN** a second one is not started

### Requirement: A turn can be stopped
The system SHALL let the user stop a running turn and keep what was logged.

#### Scenario: Stop
- **WHEN** the user clicks Stop
- **THEN** the agent stops and earlier messages remain

### Requirement: Only local use
The engine SHALL accept requests only from this machine.

#### Scenario: Foreign host name
- **WHEN** a request arrives with a host name that is not loopback
- **THEN** it is rejected
