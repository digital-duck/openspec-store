# roadmap-page Specification

## Purpose

Lets the developer see, for a chosen repo, progress against milestones and the work that remains.

## Requirements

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

### Requirement: Snapshots can be taken from the page
The page SHALL offer a snapshot name box and a Snapshot button for the selected repo.

#### Scenario: Save
- **WHEN** the user enters a name and clicks Snapshot
- **THEN** the page confirms where the snapshot was saved and shows the refreshed roadmap

#### Scenario: Not saved
- **WHEN** the name is empty, invalid or already used today
- **THEN** the page shows the reason and nothing is overwritten

### Requirement: Milestones show progress and remaining work
The page SHALL show each milestone in plan order with its goal, must progress, and its items marked `must` or `optional` with state, task counts and size, plus remaining work by size.

#### Scenario: Complete but not archived
- **WHEN** an item's change is complete and not archived
- **THEN** it is shown as not yet done and ready to archive

#### Scenario: Planned item
- **WHEN** an item has no change yet
- **THEN** it is shown as planned

### Requirement: Specs and unplanned work are visible
The page SHALL show specs with their published or draft state and related changes, and SHALL list unassigned changes.

#### Scenario: No milestones
- **WHEN** a repo has no milestone plan
- **THEN** specs and changes are still shown, with a hint naming `openspec/milestones.yaml`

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

### Requirement: The Specs view looks like the Changes view
The Specs view SHALL show the selected spec's name in a light-blue box, in the colour used for the roadmap path, with the spec's state, its changes and the changes modifying it to the right of the box and outside it.

#### Scenario: A spec is selected
- **WHEN** the user picks a spec in the Specs view
- **THEN** its name is in the box and its state and related changes are beside it, not inside it

### Requirement: Specs are listed by state
The Specs view SHALL list draft specs first, then published specs that are being modified, then published specs, each group in natural name order. Each entry SHALL keep its state mark.

#### Scenario: Mixed states
- **WHEN** a repo has draft, being-modified and published specs
- **THEN** the list shows the drafts first, then those being modified, then the published ones

#### Scenario: The first entry
- **WHEN** the address names no spec
- **THEN** the first spec of the list, a draft if there is one, is selected and shown

### Requirement: Test evidence is shown in the review tab
The Console SHALL show a change's `evidence.md` in its `review` tab under the heading "Test evidence", below `review.md` when there is one, and SHALL show the tab when either exists. It SHALL offer no Approve or Request change for the evidence.

#### Scenario: Evidence without a review [roadmap-page.1]
- **WHEN** a change has `evidence.md` and no `review.md`
- **THEN** there is a `review` tab showing the evidence, with no Approve button
- **TEST** `tests/test_test_evidence.py: test_evidence_alone_gets_a_review_tab_without_approval`

#### Scenario: Review and evidence [roadmap-page.2]
- **WHEN** a change has both
- **THEN** the tab shows the review with its actions, then the evidence
- **TEST** `tests/test_test_evidence.py: test_a_review_comes_before_the_evidence`

#### Scenario: Neither [roadmap-page.3]
- **WHEN** a change has neither
- **THEN** there is no `review` tab
- **TEST** `tests/test_test_evidence.py: test_without_either_there_is_no_review_tab`

### Requirement: The report can be run from the Changes view
In the Changes view with a change shown, the sidebar SHALL offer a "Run test evidence" button above "Snapshot name". Pressing it SHALL run the report for the selected repo and that change and then show the new evidence. No other view SHALL offer it.

#### Scenario: Pressed on a change [roadmap-page.4]
- **WHEN** the user presses the button
- **THEN** the report runs for that change and its `review` tab shows the result, or the page says why it could not
- **TEST** `tests/test_test_evidence.py: test_the_button_runs_the_report_and_shows_it`

#### Scenario: Other views [roadmap-page.5]
- **WHEN** the Milestones, Specs or Decisions view is shown, or no created change is selected
- **THEN** there is no such button
- **TEST** `tests/test_test_evidence.py: test_other_views_have_no_button`
- **TEST** `tests/test_test_evidence.py: test_without_a_created_change_there_is_no_button`
