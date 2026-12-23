# app-graph/mobile-notes Specification

## Purpose

The Notes tab on the phone: listing, searching and filtering notes of five kinds, with tags, and adding, editing and deleting them in a personal or project scope.

## Requirements

### Requirement: Notes tab and list
The app SHALL have a Notes tab listing the notes the user can see, newest first, each with its kind, title, project name or "Personal", tags, and a short excerpt, loading more on request.

#### Scenario: Open the tab
- **WHEN** a user opens the Notes tab
- **THEN** their notes are listed with a total, and "Load more" appears while more exist

#### Scenario: No notes
- **WHEN** the user has no notes
- **THEN** a message is shown, and the + control at the top still adds one

### Requirement: Search and filter
The app SHALL let the user search notes and filter them by kind and tag.

#### Scenario: Search
- **WHEN** a user types in the search box
- **THEN** the list shows only matching notes, from the first page

#### Scenario: Tag
- **WHEN** a user picks a tag
- **THEN** only notes with that tag are shown

### Requirement: Read a note
The app SHALL show a note's full content, with a url that opens in the phone's browser when tapped.

#### Scenario: Open a link
- **WHEN** a user taps a note's url
- **THEN** the address opens in the browser

### Requirement: Writing notes
The app SHALL let a user add a note (personal, or into a project where they may write) and, when the server allows, edit or delete it. A note SHALL NOT change project.

#### Scenario: Add a personal note
- **WHEN** a user fills in a title and saves
- **THEN** the note appears in the list as Personal

#### Scenario: Blank title
- **WHEN** the title is blank
- **THEN** nothing is sent and an error is shown

#### Scenario: Not the author
- **WHEN** the server says the user cannot edit a note
- **THEN** no Edit or Delete control is shown

#### Scenario: Server refusal
- **WHEN** the server answers 403 or 404 on a save or delete
- **THEN** its message is shown and the list reloads
