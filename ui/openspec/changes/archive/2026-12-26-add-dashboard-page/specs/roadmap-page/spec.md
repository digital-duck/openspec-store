# Spec Delta

## ADDED Requirements

### Requirement: A link to an unlisted change is reported
When an address names a change that the repo's roadmap does not list, the Changes view SHALL say so, name it and point to Refresh, and SHALL NOT select or show another change in its place.

#### Scenario: Change newer than the roadmap
- **WHEN** the user opens a link to change `add-y` and the roadmap file was written before `add-y` was created
- **THEN** the page says `add-y` is not in the roadmap and points to Refresh, and the list is shown with nothing selected

#### Scenario: After Refresh
- **WHEN** the user then clicks Refresh
- **THEN** `add-y` is selected and its documents are shown

#### Scenario: Another repo picked
- **WHEN** the user picks another repo in the sidebar while a change is selected
- **THEN** the new repo's first entry is shown, with no such message
