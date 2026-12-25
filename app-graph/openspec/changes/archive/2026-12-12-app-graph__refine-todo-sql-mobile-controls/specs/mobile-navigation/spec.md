## ADDED Requirements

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
