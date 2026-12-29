## ADDED Requirements

### Requirement: The chat knows the selected spec
When the user selects a spec in the Specs view, the Console SHALL show that spec's name in the chat header in place of "No change selected", SHALL NOT show a phase for it, and SHALL tell the agent with each message which spec is selected, its state and the changes that touch it. The conversation SHALL remain the one for the repo. The agent SHALL ask which change is meant when the request needs a change and several touch the spec.

#### Scenario: A published spec
- **WHEN** the user selects a published spec that no change touches
- **THEN** the chat header names the spec and the agent is told the spec and its state

#### Scenario: A spec several changes touch
- **WHEN** the user selects a spec that two changes modify and asks the agent to change it
- **THEN** the agent is told both changes and asks which one the request belongs to

#### Scenario: Leaving the Specs view
- **WHEN** the user switches to the Changes view or selects a change
- **THEN** the spec is no longer sent as context and the chat follows the selected change as before

#### Scenario: The conversation stays
- **WHEN** the user selects another spec
- **THEN** the repo's conversation continues and a running turn goes on
