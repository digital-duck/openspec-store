# Spec Delta

## Purpose

Lets the developer see, for a chosen repo, progress against milestones and the work that remains.

## ADDED Requirements

### Requirement: Page shows the roadmap of a selected repo
The console SHALL offer a Roadmap page where the user picks a listed repo or enters a local path, with a Refresh button beside the picker.

#### Scenario: First visit to an ungenerated repo
- **WHEN** the selected repo has no roadmap
- **THEN** the page says so and points to Refresh

#### Scenario: Refresh
- **WHEN** the user clicks Refresh
- **THEN** the page shows the regenerated roadmap and its update time, or the error message

### Requirement: Specs and changes can be browsed
The page SHALL keep its repo controls in the sidebar with Milestones, Specs and Changes views. Specs and Changes SHALL show a list, each entry marked with its state, beside the documents of the selected entry. Views and entries SHALL be left-aligned links whose URL names the repo, view and entry.

#### Scenario: Open a bookmarked link
- **WHEN** the user opens a URL that names a repo, view and entry
- **THEN** that entry is shown

#### Scenario: Open a change
- **WHEN** the user picks a change in the Changes view
- **THEN** its proposal, design and tasks are shown in tabs, plus tabs for any exploration notes or delta specs it has

#### Scenario: Open a spec
- **WHEN** the user picks a spec in the Specs view
- **THEN** its text, state and related changes are shown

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
