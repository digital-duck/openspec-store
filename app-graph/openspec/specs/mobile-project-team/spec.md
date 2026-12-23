# app-graph/mobile-project-team Specification

## Purpose

Lets a project's members and managers see the team, change roles, add and remove members, and manage milestones from
the phone, within the role limits the server applies on the web.

## Requirements

### Requirement: Team on the project screen
The project screen SHALL list the project's members with their email and role, for every role that can open the project.

#### Scenario: Members are listed
- **WHEN** a user opens a project
- **THEN** the screen shows each member's email and role name

### Requirement: Managing members
The project screen SHALL let an owner or manager add a member by email with a role, change a member's role, and remove a member. Other roles SHALL NOT see these controls. Only an owner may grant or change the owner role.

#### Scenario: Add a member
- **WHEN** an owner or manager enters an email and a role and taps Add member
- **THEN** the member appears in the list

#### Scenario: Unknown email
- **WHEN** the server rejects the email
- **THEN** its message is shown and what the user typed is kept

#### Scenario: Viewer or member
- **WHEN** a member or viewer opens the project
- **THEN** no add, role change or remove control is shown

### Requirement: Milestones on the project screen
The project screen SHALL list the project's milestones with name, due date and "<done> of <total> tasks", and let an owner or manager add, edit and delete them.

#### Scenario: Milestones are listed
- **WHEN** a user opens a project with milestones
- **THEN** each shows its name, due date when set, and its task counts

#### Scenario: Add and delete
- **WHEN** an owner or manager adds a milestone, or deletes one after confirming
- **THEN** the list reflects it
