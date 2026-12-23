# Spec Delta

## Purpose

Defines how a signed-in user moves between the phone app's main areas and their detail screens, so that new areas can
be added without changing the ones that exist.

## ADDED Requirements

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
The app SHALL offer Sign out on every tab.

#### Scenario: Sign out from Projects
- **WHEN** the user taps Sign out on the Projects tab
- **THEN** the stored token is removed and the sign-in screen is shown
