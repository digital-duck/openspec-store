## MODIFIED Requirements

### Requirement: The way the agent is run is configurable
The system SHALL run the agent through `claude -p` by default, or through the Claude Agent SDK when the user selects it in the app or configures it in the environment, a selection in the app taking precedence. The Console SHALL behave the same with either. The Agent SDK SHALL NOT be required unless the user selects it.

#### Scenario: Default
- **WHEN** no runner is configured and the Agent SDK is not installed
- **THEN** the Console works using `claude -p`

#### Scenario: Agent SDK selected but missing
- **WHEN** the Agent SDK is selected and not installed
- **THEN** no turn starts and the user is told what to install or set

#### Scenario: Unsupported by the selected runner
- **WHEN** the selected runner cannot provide a feature
- **THEN** the page says so and names the setting, instead of failing silently
