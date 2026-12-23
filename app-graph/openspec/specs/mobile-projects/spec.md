# app-graph/mobile-projects Specification

## Purpose

Lets a signed-in user list, find, view, create, edit and delete their projects from the phone, with the roles and
rules the server applies on the web.

## Requirements

### Requirement: List my projects
The app SHALL show the projects the signed-in user belongs to, each with its name, status, the user's role, the open
and total task counts, its due date if it has one, and a progress bar with the done count.

#### Scenario: Projects exist
- **WHEN** the Projects tab opens
- **THEN** each project is listed with name, status, role, "<open> open of <total> tasks", due date and progress

#### Scenario: No projects
- **WHEN** the user belongs to no project
- **THEN** the screen says so and offers New project

#### Scenario: Progress unavailable
- **GIVEN** the progress request fails
- **WHEN** the list is shown
- **THEN** the projects are listed without bars and without an error

#### Scenario: Refresh
- **WHEN** the user pulls the list down
- **THEN** projects and progress are loaded again from the server

### Requirement: Find projects
The app SHALL let the user narrow the list by words in the name or description, by status, by their role, and to
projects with overdue tasks.

#### Scenario: Words
- **WHEN** the user types words
- **THEN** only projects whose name or description contain every word are listed

#### Scenario: Status and role
- **WHEN** the user picks a status and a role
- **THEN** only projects with that status and that role are listed

#### Scenario: Overdue only
- **WHEN** the user turns on Overdue only
- **THEN** only projects with at least one overdue task are listed

#### Scenario: Nothing matches
- **WHEN** no project matches
- **THEN** the screen says nothing matches and offers to clear the filters

### Requirement: View a project
The app SHALL show a project's name, status, description, start and due dates, the user's role and its progress.

#### Scenario: Open
- **WHEN** the user taps a project
- **THEN** its detail screen shows those fields

#### Scenario: Not found
- **GIVEN** the project was deleted, or the user was removed from it
- **WHEN** the detail screen loads and the server answers 404
- **THEN** the screen says the project was not found and offers to go back

### Requirement: Create a project
The app SHALL let the user create a project with a name, a description, a status and optional start and due dates.

#### Scenario: Create
- **WHEN** the user fills in a name and saves
- **THEN** the project is created on the server, the user is its owner, and its detail screen opens

#### Scenario: Blank name
- **WHEN** the name is empty or only spaces
- **THEN** nothing is sent and the screen says a name is needed

#### Scenario: Server rejects it
- **WHEN** the server returns an error
- **THEN** the message is shown and what the user typed is kept

### Requirement: Edit a project by role
The app SHALL let an owner or a manager edit a project's fields and SHALL not offer editing to members or viewers.

#### Scenario: Manager edits
- **GIVEN** the user is a manager or an owner
- **WHEN** the user changes fields and saves
- **THEN** the server records the change and the detail screen shows it

#### Scenario: Member or viewer
- **GIVEN** the user is a member or a viewer
- **WHEN** the detail screen is shown
- **THEN** no Edit control is offered

#### Scenario: Refused by the server
- **GIVEN** the user's role changed since the screen loaded
- **WHEN** the server answers 403 or 404 to a save
- **THEN** the message is shown and the screen reloads the project

### Requirement: Delete a project
The app SHALL let an owner delete a project after a confirmation that says its tasks go with it.

#### Scenario: Confirmed delete
- **GIVEN** the user is an owner
- **WHEN** the user deletes and confirms
- **THEN** the project is removed on the server and the Projects tab is shown without it

#### Scenario: Cancelled
- **WHEN** the user cancels the confirmation
- **THEN** nothing changes

#### Scenario: Not an owner
- **GIVEN** the user is a manager, member or viewer
- **WHEN** the detail screen is shown
- **THEN** no Delete control is offered
