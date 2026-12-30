## MODIFIED Requirements

### Requirement: Sign out from every tab
The app SHALL offer Logoff, with the signed-in user's email above it, on every tab.

#### Scenario: Sign out from Projects
- **WHEN** the user taps Logoff on the Projects tab
- **THEN** the stored token is removed and the sign-in screen is shown

## ADDED Requirements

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
