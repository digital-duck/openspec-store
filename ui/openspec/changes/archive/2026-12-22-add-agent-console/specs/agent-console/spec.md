## Purpose

Lets the developer drive the OpenSpec workflow with a coding agent from one page, in whatever order they choose.

## ADDED Requirements

### Requirement: Chat beside the work
The Console SHALL offer a chat with the agent in the sidebar for the selected repo, keeping the list and document panes visible.

#### Scenario: Send a message
- **WHEN** the user sends a message
- **THEN** the reply and the agent's actions appear in the chat as they happen

#### Scenario: No code location
- **WHEN** the selected repo has no known code folder
- **THEN** the chat is disabled with the `graph-store register` command to run, and browsing still works

#### Scenario: Switching repo
- **WHEN** the user picks another repo
- **THEN** the chat shows that repo's conversation

### Requirement: The chat follows the phase of the work
The Console SHALL show the selected change and its phase (explore, design, build or archive) and tell the agent both with each message. The phase SHALL be derived from the change's files and the log, and SHALL NOT prevent anything.

#### Scenario: Nothing to build yet
- **WHEN** no change is selected, or the selected one holds only `explore.md`
- **THEN** the phase is explore

#### Scenario: Planning
- **WHEN** the change has planning documents, no task is done and it has not been applied
- **THEN** the phase is design

#### Scenario: Implementing
- **WHEN** the change has been applied, or some of its tasks are done, and tasks remain
- **THEN** the phase is build

#### Scenario: Finished
- **WHEN** all tasks are done or the change is archived
- **THEN** the phase is archive

#### Scenario: Selection changes
- **WHEN** the user selects another change
- **THEN** the shown phase follows it and the conversation continues

### Requirement: The user answers the agent
The Console SHALL show each pending permission request and agent question, and send the user's answer.

#### Scenario: Permission
- **WHEN** the agent asks to run a command that is not already allowed
- **THEN** the command is shown in full with Allow once, Allow for this session and Deny

#### Scenario: Question
- **WHEN** the agent asks a question with options
- **THEN** the options are shown and the chosen one is sent

### Requirement: The view follows the files
After each agent turn the Console SHALL show the repo's current changes and documents.

#### Scenario: Task ticked
- **WHEN** the agent completes a task during Apply
- **THEN** the task counts and documents update without pressing Refresh

### Requirement: Thin client
The Console SHALL hold no rules of its own and SHALL NOT read the database, git or the repo's files directly.

#### Scenario: Engine unreachable
- **WHEN** the engine cannot be reached
- **THEN** the page shows a clear error and does not crash
