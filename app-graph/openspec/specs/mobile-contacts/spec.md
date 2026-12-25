# app-graph/mobile-contacts Specification

## Purpose

The Contacts tab on the phone: listing, searching and filtering contacts, their details to dial, mail or browse, and adding, editing and deleting them in a personal or project scope.

## Requirements

### Requirement: Contacts tab and list
The app SHALL have a Contacts tab listing the contacts the user can see by name, each with its kind, organisation, job title, project name or "Personal" and tags, loading more on request.

#### Scenario: Open the tab
- **WHEN** a user opens the Contacts tab
- **THEN** their contacts are listed with a total, and "Load more" appears while more exist

#### Scenario: No contacts
- **WHEN** the user has no contacts
- **THEN** a message is shown, and the + control at the top still adds one

### Requirement: Search and filter
The app SHALL let the user search contacts and filter them by kind and tag, the tag choice being the same as in Notes.

#### Scenario: Search
- **WHEN** a user types in the search box
- **THEN** the list shows only matching contacts, from the first page

#### Scenario: Tag
- **WHEN** a user picks a tag
- **THEN** only contacts with that tag are shown

### Requirement: Read a contact and use its details
The app SHALL show a contact's full content, with its details, and open a phone number in the dialler, an email in the mail app and a web address in the browser when tapped, and show the tasks and notes linked to it.

#### Scenario: Call
- **WHEN** a user taps a phone detail
- **THEN** the dialler opens with that number

#### Scenario: Linked items
- **WHEN** a user taps a linked task or note
- **THEN** that task or note opens

### Requirement: Writing contacts
The app SHALL let a user add a contact with any number of details (personal, or into a project where they may write) and, when the server allows, edit or delete it. A contact SHALL NOT change project.

#### Scenario: Add a person with a phone
- **WHEN** a user fills in a name, adds a phone detail and saves
- **THEN** the contact appears in the list with that detail on its screen

#### Scenario: Blank name
- **WHEN** the name is blank
- **THEN** nothing is sent and an error is shown

#### Scenario: Not the author
- **WHEN** the server says the user cannot edit a contact
- **THEN** no Edit or Delete control is shown

#### Scenario: Server refusal
- **WHEN** the server answers 403 or 404 on a save or delete
- **THEN** its message is shown and the contact reloads
