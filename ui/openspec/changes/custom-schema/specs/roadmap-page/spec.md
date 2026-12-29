## MODIFIED Requirements

### Requirement: Specs and changes can be browsed
The page SHALL keep its repo controls in the sidebar with Milestones, Specs and Changes views. Specs and Changes SHALL show a list, each entry marked with its state, beside the documents of the selected entry. The view SHALL be picked from a dropdown and entries SHALL be left-aligned links; the URL names the store, repo, view and entry.

#### Scenario: Open a bookmarked link
- **WHEN** the user opens a URL that names a store, repo, view and entry
- **THEN** that entry is shown

#### Scenario: Link from before stores
- **WHEN** the user opens a URL that names a repo, view and entry but no store
- **THEN** the repo's own store is selected and that entry is shown

#### Scenario: Link names the wrong store
- **WHEN** a URL names a store that does not hold the repo it names
- **THEN** the repo is shown in its own store and the page says the link named another store

#### Scenario: Open a change
- **WHEN** the user picks a change in the Changes view
- **THEN** its proposal, design and tasks are shown in tabs, plus a tab for exploration notes if it has them, and one specs tab for its delta specs, picked from a list of all of them

#### Scenario: Open a spec
- **WHEN** the user picks a spec in the Specs view
- **THEN** its text, state and related changes are shown

#### Scenario: Tab order
- **WHEN** a change has every document
- **THEN** the tabs are explore, proposal, specs, design, tasks, verify, review and security, in that order

#### Scenario: A change with a verify document
- **WHEN** the user picks a change that has a `verify.md`
- **THEN** a verify tab is shown after the tasks tab

#### Scenario: A change with a review
- **WHEN** the user picks a change that has a `review.md`
- **THEN** a review tab is shown after the tasks and verify tabs

#### Scenario: A change with neither
- **WHEN** the user picks a change that has neither
- **THEN** there is no verify or review tab

#### Scenario: A change with a security assessment
- **WHEN** the user picks a change that has a `security.md`
- **THEN** a security tab is shown last
