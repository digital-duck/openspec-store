## MODIFIED Requirements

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
