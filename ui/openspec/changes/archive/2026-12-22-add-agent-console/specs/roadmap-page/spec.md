## MODIFIED Requirements

### Requirement: Page shows the roadmap of a selected repo
The app SHALL offer a Console page where the user picks a repo registered with `graph-store`, with a Refresh button by the picker.

#### Scenario: First visit to an ungenerated repo
- **WHEN** the selected repo has no roadmap
- **THEN** the page says so and points to Refresh

#### Scenario: Refresh
- **WHEN** the user clicks Refresh
- **THEN** the page shows the regenerated roadmap and its update time, or the error message

#### Scenario: Not registered
- **WHEN** a link names a repo that is not registered
- **THEN** the page says to register it and shows nothing from it
