# Spec Delta

## ADDED Requirements

### Requirement: Changes of a cloned repo run side by side
In a repo whose changes have their own worktrees, the system SHALL keep one conversation per change and one for work with no change selected. It SHALL run at most one turn at a time in each, and turns of different ones at the same time, within the limit on running turns. Accept All, Stop and a new conversation SHALL apply to that one conversation only.

#### Scenario: Two changes at once
- **WHEN** a turn runs for `add-foo` and the user sends a message for `add-bar`
- **THEN** both run, each in its own folder

#### Scenario: Same change
- **WHEN** a turn runs or waits for an answer in `add-foo` and another message is sent for `add-foo`
- **THEN** it is refused, naming `add-foo`

#### Scenario: Accept All
- **WHEN** Accept All is turned on in the conversation of `add-foo`
- **THEN** requests in the conversation of `add-bar` still wait

#### Scenario: Restart
- **WHEN** the engine restarts and the user sends a message for `add-foo`
- **THEN** the agent continues the conversation of `add-foo`

### Requirement: One archive at a time
The system SHALL NOT start an Archive while another Archive of the same OpenSpec root is running, because both write the main specs.

#### Scenario: Second archive
- **WHEN** `add-foo` is being archived and the user clicks Archive on `add-bar`
- **THEN** it is refused, naming `add-foo`

## MODIFIED Requirements

### Requirement: The agent works in the repo and its store
The system SHALL run the agent in the repo's own folder, or in the change's worktree where the repo has them, with access to its OpenSpec store, using the user's own Claude Code skills, instructions and settings.

#### Scenario: Store outside the repo
- **WHEN** the repo points at a store
- **THEN** the agent reads and writes the change there

#### Scenario: Skills
- **WHEN** a skill command is sent
- **THEN** the skill runs as it does in the terminal

#### Scenario: Worktree
- **WHEN** a turn runs in a change's worktree
- **THEN** the agent reads and writes the change in the same store as every other change of the repo

### Requirement: A conversation continues
The system SHALL keep the agent session of each repo, or of each change where changes have their own worktrees, so later messages continue it, also after an engine restart, and SHALL let the user start a new one.

#### Scenario: Restart
- **WHEN** the engine restarts and the user sends a message
- **THEN** the agent continues the same conversation

#### Scenario: One turn at a time
- **WHEN** a turn is running for a repo whose changes have no worktrees of their own
- **THEN** a second one is not started
