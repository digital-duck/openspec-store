# chat-log Specification

## Purpose

Lets the developer find and reread the conversations with the coding agent that the system has recorded.

## Requirements

### Requirement: Recorded conversations are listed
The system SHALL list every recorded conversation of the workspace, newest activity first, with its repo, the changes it touched, when it was last active and how many turns it had. A conversation SHALL be listed whether it is open or closed, and whether or not its repo is still registered.

#### Scenario: A closed conversation
- **WHEN** the user started a new conversation and opens the Chat Log
- **THEN** both the old one and the new one are listed

#### Scenario: Nothing recorded
- **WHEN** no conversation has been recorded
- **THEN** the page says so

### Requirement: The list can be filtered and searched
The system SHALL filter the list by repo, by change and by a date from which there was activity, and SHALL search, ignoring case, the text the user sent, the agent's replies and questions, errors, and the commands and file paths of its actions. Filters and search SHALL apply together. The changes offered to filter by SHALL be those of the chosen repo.

#### Scenario: Choosing a repo narrows the changes
- **WHEN** the user picks a repo
- **THEN** only that repo's changes are offered, and a chosen change of another repo is cleared

#### Scenario: Search finds a command
- **WHEN** the user searches for a word that appears only in a command the agent asked to run
- **THEN** that conversation is listed

#### Scenario: Text outside ASCII
- **WHEN** the user searches for a recorded word with accented or non-Latin characters
- **THEN** it is found

#### Scenario: No match
- **WHEN** nothing matches the filters
- **THEN** the page says so

### Requirement: A conversation is read turn by turn
The system SHALL show a chosen conversation in order, grouped into turns, each with when it was sent, the change and phase, how it ended, its duration and the token counts that were reported. Messages SHALL be shown; actions and permission answers SHALL be collapsed, with their number and the number denied or refused visible without opening them. Each permission answer SHALL say whether the user gave it or it was accepted automatically.

#### Scenario: Open the actions
- **WHEN** the user opens a turn's actions
- **THEN** each command is shown in full with its answer

#### Scenario: A turn that did not finish
- **WHEN** a turn has no recorded end
- **THEN** it is shown as not finished, without made-up figures

### Requirement: The log is read-only and honest about its limits
The Chat Log SHALL NOT change or delete anything recorded and SHALL NOT start, stop or answer the agent. It SHALL say that command output and hidden reasoning are not recorded.

#### Scenario: Reading during a turn
- **WHEN** the user reads the log while a turn is running
- **THEN** the turn goes on unchanged

### Requirement: The model of a turn is shown
The system SHALL record, for each turn, the model the agent reported using, and the Chat Log SHALL show it. A turn with none recorded SHALL say nothing about the model.

#### Scenario: Model changed between turns
- **WHEN** two turns of a conversation used different models
- **THEN** each turn shows its own

#### Scenario: Older turn
- **WHEN** a turn was recorded before models were
- **THEN** no model is shown or guessed

### Requirement: The list can be filtered by store
When repos are held by more than one store, the Chat Log SHALL offer a Store filter above the Repo filter, with all stores or one. A chosen store SHALL narrow the conversations, the Repo choices and the Change choices to the repos that store holds. With one store, the filter SHALL NOT be shown.

#### Scenario: Choosing a store narrows the list
- **WHEN** the user picks a store
- **THEN** only conversations of that store's repos are listed, and only those repos and their changes are offered

#### Scenario: A repo of another store is cleared
- **WHEN** a repo is chosen and the user then picks a store that does not hold it
- **THEN** the repo choice returns to All

#### Scenario: One store
- **WHEN** every repo is held by one store
- **THEN** no Store filter is shown and the page behaves as before

#### Scenario: Nothing recorded in the store
- **WHEN** a store is chosen and none of its repos has a conversation
- **THEN** the page says nothing matches the filters, not that nothing was ever recorded
