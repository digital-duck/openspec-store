## MODIFIED Requirements

### Requirement: Page shows the roadmap of a selected repo
The app SHALL offer a Console page where the user picks a store and then a repo registered with the store tool, with a Refresh button by the picker. The Store dropdown SHALL list the stores that hold the registered repos, and the Repo dropdown only the picked store's repos. With a single store the Store dropdown SHALL be hidden.

#### Scenario: First visit to an ungenerated repo
- **WHEN** the selected repo has no roadmap
- **THEN** the page says so and points to Refresh

#### Scenario: Refresh
- **WHEN** the user clicks Refresh
- **THEN** the page shows the regenerated roadmap and its update time, or the error message

#### Scenario: Not registered
- **WHEN** a link names a repo that is not registered
- **THEN** the page says to register it and shows nothing from it

#### Scenario: Two stores
- **WHEN** repos are held by two stores
- **THEN** the Store dropdown offers both and the Repo dropdown lists only the picked store's repos

#### Scenario: Changing store
- **WHEN** the user picks another store
- **THEN** that store's first repo is selected and shown

#### Scenario: One store
- **WHEN** every repo is held by one store
- **THEN** no Store dropdown is shown and the page behaves as it did before stores were offered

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
- **THEN** its proposal, design and tasks are shown in tabs, plus tabs for any exploration notes or delta specs it has

#### Scenario: Open a spec
- **WHEN** the user picks a spec in the Specs view
- **THEN** its text, state and related changes are shown
