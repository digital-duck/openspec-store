# app-graph/mobile-personal-tasks Specification

## Purpose

Lets a signed-in user see, add, finish and delete their own personal tasks (tasks that belong to no project) from the
phone, with the same rules the server applies on the web.

## Requirements

### Requirement: List personal tasks
The app SHALL show the signed-in user's personal tasks, and only those, ordered with unfinished tasks before done ones.

#### Scenario: Tasks exist
- **WHEN** the tasks screen opens
- **THEN** each personal task is listed with its title, status and due date, if it has one

#### Scenario: Project tasks hidden
- **GIVEN** the user also belongs to projects with tasks assigned to them
- **WHEN** the tasks screen opens
- **THEN** those project tasks are not listed

#### Scenario: No tasks
- **WHEN** the user has no personal tasks
- **THEN** the screen says so and offers the add control

#### Scenario: Refresh
- **WHEN** the user pulls the list down
- **THEN** the list is loaded again from the server

### Requirement: Add a personal task
The app SHALL let the user add a personal task by title, in a quick-add row that the + control at the top of the Tasks tab shows and hides.

#### Scenario: Add
- **WHEN** the user shows the row, enters a title and confirms
- **THEN** the task is created on the server and appears in the list as not done, and the row is cleared and closed

#### Scenario: Blank title
- **WHEN** the title is empty or only spaces
- **THEN** no request is sent

#### Scenario: Server rejects the task
- **WHEN** the server returns an error, such as a title over 200 characters
- **THEN** the message is shown and the typed title is kept

### Requirement: Finish and reopen a task
The app SHALL let the user mark a personal task done and mark it not done again.

#### Scenario: Mark done
- **WHEN** the user checks an unfinished task
- **THEN** the server records it as done and the list shows it as done

#### Scenario: Reopen
- **WHEN** the user unchecks a done task
- **THEN** the server records it as not done and the list shows it as not done

### Requirement: Delete a task
The app SHALL let the user delete a personal task after confirming.

#### Scenario: Confirmed delete
- **WHEN** the user deletes a task and confirms
- **THEN** the task is removed on the server and from the list

#### Scenario: Cancelled delete
- **WHEN** the user cancels the confirmation
- **THEN** nothing changes

### Requirement: Failed actions leave the list true
The app SHALL show the list as the server has it after any failed action and SHALL tell the user what failed.

#### Scenario: Network failure on a change
- **WHEN** marking a task done fails because the server is unreachable
- **THEN** the task still shows as not done and an error names the action and the address tried

#### Scenario: Task gone
- **GIVEN** the task was deleted elsewhere
- **WHEN** the user acts on it and the server answers 404
- **THEN** the task is removed from the list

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
