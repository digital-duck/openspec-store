# app-graph/mobile-project-tasks Specification

## Purpose

Lets a project member list, add, edit and delete the formal tasks of a project from the phone, with assignee, milestone
tags and the role limits the server applies on the web.

## Requirements

### Requirement: Project task list
The app SHALL show a project's tasks on their own screen, opened from the project screen, listing for each task its title, status, priority, assignee email when set, milestone name when set, tags and due date when set.

#### Scenario: Open the list
- **WHEN** a user taps Tasks on a project
- **THEN** the project's tasks are listed and Back returns to the project

#### Scenario: Filter
- **WHEN** a user picks a status or turns on "Assigned to me"
- **THEN** only matching tasks are shown, and with none a message and Clear filters appear

### Requirement: Writing project tasks
The app SHALL let an owner, manager or member add, edit and delete a project's tasks, choosing the assignee among the project's members and the milestone among its milestones, and entering tags. A viewer SHALL see no add, edit or delete control.

#### Scenario: Add a task
- **WHEN** a writer fills in a title and saves
- **THEN** the task appears in the list with the chosen assignee, milestone and tags

#### Scenario: Role changed meanwhile
- **WHEN** the server answers 403 to a save or delete
- **THEN** its message is shown and the list reloads

#### Scenario: Viewer
- **WHEN** a viewer opens the project's tasks
- **THEN** the tasks are listed with no write controls

### Requirement: Move a personal task into a project
The personal task edit screen SHALL let the user move the task into one of the projects where their role is owner, manager or member. Moving SHALL keep the task's title, description, status, priority and due date, and the task SHALL then appear under that project's tasks and no longer in the personal list.

#### Scenario: Move
- **WHEN** the user opens a personal task, taps Move to project and picks a project
- **THEN** the task leaves the personal list and is listed under that project's tasks with its fields unchanged

#### Scenario: Refused
- **WHEN** the server refuses the move (role changed, project gone)
- **THEN** its message is shown and the task stays personal

#### Scenario: No project to move to
- **WHEN** the user has no project where they may write
- **THEN** the screen says so and offers no choice
