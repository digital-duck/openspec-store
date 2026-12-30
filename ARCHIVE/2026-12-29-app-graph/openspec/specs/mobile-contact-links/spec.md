# app-graph/mobile-contact-links Specification

## Purpose

Linking and unlinking contacts on a project task or a note on the phone, from a picker of the contacts the server says may be linked, with a confirmation before unlinking.

## Requirements

### Requirement: Linked contacts
The app SHALL show the contacts linked to a project task or a note on its screen, each opening the contact when tapped.

#### Scenario: Open a note with links
- **WHEN** a user opens a note that has linked contacts
- **THEN** a Contacts section lists them with name, organisation, email and phone when known

#### Scenario: Open a linked contact
- **WHEN** a user taps a linked contact
- **THEN** the contact screen opens

#### Scenario: No links
- **WHEN** nothing is linked
- **THEN** the section says so

### Requirement: Link a contact
The app SHALL let a user who may link choose a contact from a dropdown of the ones that can be linked and link it, from a + control beside the Contacts heading.

#### Scenario: Link
- **WHEN** a user taps +, picks a contact and taps Link
- **THEN** the contact appears in the linked list and is no longer offered

#### Scenario: Nothing chosen
- **WHEN** no contact is chosen and Link is tapped
- **THEN** nothing is sent

#### Scenario: Not allowed
- **WHEN** the server says the user cannot link
- **THEN** no + control and no Unlink control is shown

### Requirement: Unlink a contact
The app SHALL let a user who may link unlink a contact, after a confirmation.

#### Scenario: Unlink
- **WHEN** a user taps Unlink and confirms
- **THEN** the contact leaves the list and is offered again

#### Scenario: Server refusal
- **WHEN** the server answers 403 or 404 to a link or an unlink
- **THEN** its message is shown and the section reloads
