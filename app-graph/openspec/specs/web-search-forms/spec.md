# app-graph/web-search-forms Specification

## Purpose

How the web list pages lay out their search: Words, the Search button below it, then the filters; the status filter for finished tasks; the Organization spelling.

## Requirements

### Requirement: Search form layout
The search form of the Projects, Tasks, Notes, Contacts and Users pages SHALL show the Words box first, the Search button directly below it with a width that matches its label, and the other fields (dropdowns and checkboxes) in a row below the button.

#### Scenario: Projects
- **WHEN** the Projects page is shown
- **THEN** the Words box is on top, the Search button below it, and Status, My role and Overdue only in a row below

#### Scenario: Contacts
- **WHEN** the Contacts page is shown
- **THEN** Organization is beside Words, the form is in a white card, and Kind and Where are below the Search button

### Requirement: Finished tasks follow the status filter
The Tasks page SHALL hide finished tasks unless the Status filter is Done, and SHALL NOT offer a separate Show done checkbox.

#### Scenario: Done status
- **WHEN** the user chooses Done in the Status dropdown
- **THEN** finished tasks are listed

### Requirement: Organization spelling
The web app SHALL spell the visible word Organization with a z in the contact search, the contact form and the organization badge.

#### Scenario: Contact form
- **WHEN** the contact form is shown
- **THEN** its label reads Organization
