## MODIFIED Requirements

### Requirement: Specs and changes can be browsed
The page SHALL keep its repo controls in the sidebar with Milestones, Specs and Changes views. Specs and Changes SHALL show a list, each entry marked with its state, beside the documents of the selected entry. The view SHALL be picked from a dropdown and entries SHALL be left-aligned links; the URL names the repo, view and entry.

#### Scenario: Open a bookmarked link
- **WHEN** the user opens a URL that names a repo, view and entry
- **THEN** that entry is shown

#### Scenario: Open a change
- **WHEN** the user picks a change in the Changes view
- **THEN** its proposal, design and tasks are shown in tabs, plus tabs for any exploration notes or delta specs it has

#### Scenario: Open a spec
- **WHEN** the user picks a spec in the Specs view
- **THEN** its text, state and related changes are shown
