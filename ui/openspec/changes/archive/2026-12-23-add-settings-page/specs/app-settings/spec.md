## Purpose

Lets the developer see and choose how the app runs the coding agent, without editing environment variables.

## ADDED Requirements

### Requirement: The developer chooses how the agent runs
The system SHALL offer a Settings page to choose the runner (`claude -p` or the Agent SDK), the model and the effort level, each also able to be left at its default. A choice SHALL be kept across restarts, SHALL apply to all repos from the next turn without restarting the engine, and SHALL NOT change a turn that is running.

#### Scenario: Choose a model
- **WHEN** the user picks a model and sends a message
- **THEN** the turn uses that model

#### Scenario: Default
- **WHEN** nothing has been chosen
- **THEN** the app behaves as its environment and Claude Code's own settings say

#### Scenario: Selected runner not available
- **WHEN** the user picks the Agent SDK and it is not installed
- **THEN** the page says what to install and the choice is not saved

### Requirement: The developer sets how many turns run at once
The Settings page SHALL let the user set the limit on running turns, from 1 to 10, or leave it at its default. It SHALL apply from the next message and SHALL NOT stop a turn that is running.

#### Scenario: Raise the limit
- **WHEN** the limit was reached and the user raises it
- **THEN** the next message starts a turn

#### Scenario: Lower it below what is running
- **WHEN** more turns are running than the new limit
- **THEN** they go on, and no further turn starts until fewer than the limit run

#### Scenario: Out of range
- **WHEN** a request sets the limit below 1 or above 10
- **THEN** it is refused and nothing changes

### Requirement: What is in force is visible
For each setting the page SHALL show the value the next turn will use as far as the system knows it, and where it comes from: the user's choice, the engine's environment, or the default. It SHALL show the Claude Code sign-in state.

#### Scenario: Model set by the environment
- **WHEN** no model is chosen and the engine's environment names one
- **THEN** the page shows that name and says it comes from the environment

### Requirement: Installed agents are shown
The page SHALL show which known coding agents are installed, with their versions, and SHALL allow selecting only those the system can run with permission requests reaching the user.

#### Scenario: An agent without support
- **WHEN** another agent is installed
- **THEN** it is shown as not supported yet and cannot be selected

### Requirement: Settings cannot widen what the agent may do
The page and its routes SHALL accept only values from the lists and ranges the engine offers, SHALL NOT accept program paths, addresses or keys, and SHALL NOT affect permission requests. Models beyond the built-in names SHALL be added only by editing the settings file.

#### Scenario: A value that is not offered
- **WHEN** a request sets a value the engine does not offer
- **THEN** it is refused and nothing changes

#### Scenario: Unreadable settings file
- **WHEN** the settings file cannot be read as settings
- **THEN** the reason is shown, the file is not overwritten and no turn starts until it is fixed
