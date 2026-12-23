# Spec Delta

## ADDED Requirements

### Requirement: Edit a personal task
The app SHALL let the user change a personal task's title, description, status, priority and due date, and save the
change only when the user confirms.

#### Scenario: Open for editing
- **WHEN** the user taps a task in the list
- **THEN** an edit screen opens showing the task's current title, description, status, priority and due date

#### Scenario: Save
- **WHEN** the user changes one or more fields and taps Save
- **THEN** only the changed fields are sent to the server, the screen closes and the list shows the saved task

#### Scenario: Clear the due date
- **WHEN** the user removes the due date and saves
- **THEN** the task has no due date on the server and in the list

#### Scenario: Cancel
- **WHEN** the user leaves the edit screen without saving
- **THEN** nothing is sent and the task is unchanged

#### Scenario: Blank title
- **WHEN** the title is empty or only spaces
- **THEN** Save does nothing and the screen says a title is needed

#### Scenario: Server rejects the change
- **WHEN** the server returns an error, such as a title over 200 characters
- **THEN** the message is shown and the edit screen keeps what the user typed

#### Scenario: Task gone
- **GIVEN** the task was deleted elsewhere
- **WHEN** the user saves and the server answers 404
- **THEN** the screen closes and the task is gone from the list

### Requirement: Set the full status of a task
The app SHALL let the user set a personal task to backlog, in progress or done, and SHALL keep a task's status when
other fields are edited.

#### Scenario: In progress
- **WHEN** the user sets the status to in progress and saves
- **THEN** the server records in progress and the list shows it as unfinished

#### Scenario: Status kept
- **GIVEN** a task is in progress
- **WHEN** the user edits only its title and saves
- **THEN** the status is still in progress

### Requirement: Search and filter personal tasks
The app SHALL let the user narrow the personal task list by text and by status, and SHALL hide done tasks unless asked.

#### Scenario: Search by text
- **WHEN** the user types text into the search box
- **THEN** the list shows only personal tasks whose title or description match, as the server returns them

#### Scenario: Filter by status
- **WHEN** the user picks a status
- **THEN** the list shows only personal tasks with that status

#### Scenario: Done hidden by default
- **WHEN** the tasks screen opens
- **THEN** done tasks are not listed, and a control shows them

#### Scenario: Nothing matches
- **WHEN** a search or filter matches no task
- **THEN** the screen says nothing matches and offers to clear the filters

### Requirement: Show priority and due date
The app SHALL show each personal task's priority and due date in the list and SHALL mark an unfinished task whose due
date has passed.

#### Scenario: Overdue
- **GIVEN** an unfinished task whose due date is before today
- **WHEN** the list is shown
- **THEN** that task's due date is marked as overdue

#### Scenario: Done is not overdue
- **GIVEN** a done task whose due date is before today
- **WHEN** the list is shown
- **THEN** its due date is not marked as overdue
