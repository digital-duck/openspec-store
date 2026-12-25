# app-graph/mobile-comments Specification

## Purpose

Reading, adding and deleting the comments on a project task or a note on the phone, with the add control and the delete confirmation driven by what the server allows.

## Requirements

### Requirement: Comment list
The app SHALL show the comments of a project task and of a note on its screen, oldest first, each with its author's email, its date and its text.

#### Scenario: Open a task with comments
- **WHEN** a user opens a project task that has comments
- **THEN** a Comments section lists them oldest first with author, date and text

#### Scenario: No comments
- **WHEN** the task or note has no comments
- **THEN** the section says so

### Requirement: Add a comment
The app SHALL let a user who may write add a comment from a + control beside the Comments heading, and SHALL NOT offer it to a viewer.

#### Scenario: Add
- **WHEN** a writer taps +, types a text and posts
- **THEN** the comment appears at the end of the list and the box closes

#### Scenario: Blank text
- **WHEN** the text is empty or only spaces
- **THEN** nothing is sent and an error is shown

#### Scenario: Viewer
- **WHEN** the server says the user cannot write
- **THEN** no + control is shown

### Requirement: Delete a comment
The app SHALL let a user delete a comment the server allows them to, after a confirmation.

#### Scenario: Delete
- **WHEN** a user taps Delete on their comment and confirms
- **THEN** the comment is removed from the list

#### Scenario: Not allowed
- **WHEN** the server says a comment cannot be deleted by the user
- **THEN** that comment has no Delete control

#### Scenario: Server refusal
- **WHEN** the server answers 403 or 404 to an add or a delete
- **THEN** its message is shown and the comments reload
