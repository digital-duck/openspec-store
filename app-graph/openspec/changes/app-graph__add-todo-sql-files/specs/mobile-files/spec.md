## ADDED Requirements

### Requirement: Browse files
The app SHALL open a Files screen from a header button and list the files the user can see, with a type dropdown, a search box and paging, and a thumbnail for images.

#### Scenario: Filter by type
- **WHEN** a user picks image in the Type dropdown
- **THEN** only images are listed

### Requirement: Add a file
The app SHALL let the user add a file from a + control by taking a photo, choosing a photo, or choosing a document, showing progress and the server's message on a refusal.

#### Scenario: Add a photo
- **WHEN** a user taps +, takes a photo and confirms
- **THEN** the photo is uploaded and appears in the list

#### Scenario: Too large
- **WHEN** the server refuses a file as too large
- **THEN** its message is shown and nothing is added

### Requirement: Preview and use
The app SHALL show an image, open a document with the phone's own viewer, and let the owner or a project manager rename, attach and delete a file after a confirmation.

#### Scenario: Open a document
- **WHEN** a user opens a document
- **THEN** it opens with the phone's own viewer

### Requirement: Attachments on tasks and notes
The app SHALL show the attached files on a project task and a note, open them when tapped, and let a writer attach and detach them.

#### Scenario: Attach to a task
- **WHEN** a writer picks a file in a task's Attachments section
- **THEN** it is listed there
