## ADDED Requirements

### Requirement: Actions are shortcuts with no required order
The Console SHALL offer Explore, Design, Apply and Archive buttons, each sending the matching OpenSpec skill to the agent, keep them in one row in that order with the one fitting the phase highlighted, and SHALL NOT require any earlier step. Design SHALL send the propose skill, naming the selected change if there is one. A button with nothing to act on (no change selected for Apply or Archive, or an archived change) SHALL be disabled and say why.

#### Scenario: Apply a change
- **WHEN** the user clicks Apply on a selected change
- **THEN** the agent is asked to apply that change

#### Scenario: Any order
- **WHEN** the user applies a change that was never approved
- **THEN** the agent starts

#### Scenario: Archived change
- **WHEN** the selected change is archived
- **THEN** Design, Apply and Archive are disabled and Explore works

### Requirement: Document actions sit above the document
The Console SHALL show Request change and Approve for a document as links above its text.

#### Scenario: Long document
- **WHEN** a document is longer than the screen
- **THEN** both links are visible without scrolling to its end

#### Scenario: Request a change
- **WHEN** the user enters what should change and submits
- **THEN** the agent receives the change, the document and the comment

### Requirement: A brainstorm can be kept
The Console SHALL let the user save an exploration as a change's `explore.md`.

#### Scenario: Save
- **WHEN** the user names a change and saves the exploration
- **THEN** the agent creates the change if needed and writes `explore.md`, and the page shows it

### Requirement: The agent waits for decisions it asks for
When the agent needs a decision from the user, the system SHALL record it as pending and the agent SHALL NOT continue that work until the user resolves it. The agent SHALL NOT resolve a decision on the user's behalf.

#### Scenario: Agent asks
- **WHEN** the agent asks the user a question during a turn
- **THEN** a pending entry is written, the question is shown in the chat and the agent waits

#### Scenario: Answered
- **WHEN** the user answers in the chat or the Decisions view
- **THEN** the entry records the answer and the agent continues

#### Scenario: Answered after a restart
- **WHEN** the engine restarted while a decision was pending and the user then answers
- **THEN** the answer is recorded and sent to the same conversation

#### Scenario: Permission prompt
- **WHEN** the agent asks to run a command
- **THEN** the answer is logged and no decisions entry is written

### Requirement: Decisions have their own view
The Console SHALL offer a Decisions view beside Milestones, Specs and Changes, listing pending decisions first, with the number pending shown on its link.

#### Scenario: Something is waiting
- **WHEN** a repo has pending decisions
- **THEN** the link shows how many, and picking one shows its question, options, an answer box and its change

#### Scenario: Written outside the Console
- **WHEN** an entry was added from a terminal
- **THEN** the view shows it
