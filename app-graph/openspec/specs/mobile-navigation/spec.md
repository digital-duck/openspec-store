# app-graph/mobile-navigation Specification

## Purpose

Defines how a signed-in user moves between the phone app's main areas and their detail screens, so that new areas can
be added without changing the ones that exist.

## Requirements

### Requirement: Tab bar for the main areas
The signed-in app SHALL show a tab bar with one tab for each main area that exists, and SHALL open on the Tasks tab.

#### Scenario: Tabs
- **WHEN** the user is signed in
- **THEN** the tab bar offers Tasks and Projects, and Tasks is selected

#### Scenario: Switch tab
- **WHEN** the user taps Projects
- **THEN** the projects list is shown and the Projects tab is selected

#### Scenario: Signed out
- **WHEN** the user is signed out
- **THEN** no tab bar is shown, only the sign-in screen

### Requirement: Detail screens sit above the tabs
A detail screen (a task, a project) SHALL open over the tab bar with a way back, and going back SHALL return to the
tab and list position it was opened from.

#### Scenario: Open and return
- **GIVEN** the user opened a project from the Projects tab
- **WHEN** the user goes back
- **THEN** the Projects tab is shown again

### Requirement: Sign out from every tab
The app SHALL offer Logoff, with the signed-in user's email above it, on every tab.

#### Scenario: Sign out from Projects
- **WHEN** the user taps Logoff on the Projects tab
- **THEN** the stored token is removed and the sign-in screen is shown

### Requirement: Add control in the header
Every tab SHALL show its add control as a small + button right after the tab's title, not below the filters.

#### Scenario: Add from a list
- **WHEN** the user taps + on the Notes, Contacts or Projects tab
- **THEN** the screen for a new note, contact or project opens

#### Scenario: Quick add on Tasks
- **WHEN** the user taps + on the Tasks tab
- **THEN** the quick-add row is shown, or hidden if it was shown

### Requirement: Same search box on every list
The Tasks, Projects, Notes and Contacts tabs SHALL use the same search box, a text input with a magnifier emoji at its right end.

#### Scenario: Search box
- **WHEN** any of these tabs is shown
- **THEN** a magnifier emoji is shown at the right end of its search input, which looks the same on every tab

### Requirement: Tab icons
Each tab SHALL have its own emoji icon.

#### Scenario: Icons
- **WHEN** the tab bar is shown
- **THEN** every tab shows an emoji icon above its name

### Requirement: Filters are dropdowns
The list screens SHALL offer their choice filters (status, role, type, tag) as dropdowns that show the current choice, not as rows of buttons.

#### Scenario: Pick a choice
- **WHEN** a user opens a dropdown and picks a choice
- **THEN** the dropdown closes, shows the choice, and the list is filtered by it

#### Scenario: Default choice
- **WHEN** a list screen is first shown
- **THEN** every dropdown shows its first choice (All, or Any on the Projects tab)

### Requirement: Primary buttons are blue
The Back button on the project, project tasks, note and contact screens, and the Tasks button on the project screen, SHALL have a blue background and white text.

#### Scenario: Back button
- **WHEN** a project screen is shown
- **THEN** Back and Tasks are blue buttons, not grey ones
