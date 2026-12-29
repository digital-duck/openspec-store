## ADDED Requirements

### Requirement: Every open page shows the current state
An open Console SHALL show, within a few seconds and without being clicked, what changed elsewhere for its repo: a turn starting or ending, new messages, a waiting permission request or question, Accept All being turned on or off, and a new conversation. When nothing changed, the page SHALL NOT be redrawn.

#### Scenario: Accept All turned on in another tab
- **WHEN** the user turns on Accept All in one tab
- **THEN** another idle tab of that repo shows it on

#### Scenario: A turn started elsewhere
- **WHEN** a turn starts in one tab
- **THEN** another tab shows it running and can stop it

#### Scenario: Nothing happened
- **WHEN** nothing changes for a repo
- **THEN** what the user is reading or typing is left alone
