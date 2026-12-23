# app-graph/web-navigation Specification

## Purpose

Icons on the web app's sidebar and the symbols on its add and search buttons, matching the phone app's tabs.

## Requirements

### Requirement: Sidebar icons match the phone
The web sidebar SHALL show, before each page name, the same emoji as the phone's tab for it, as a decorative element, and SHALL keep the plain name as the link's text.

#### Scenario: Sidebar
- **WHEN** a user is signed in
- **THEN** the sidebar lists Projects with 📁, Tasks with ✅, Notes with 📝 and Contacts with 👤

### Requirement: Add and search buttons carry their symbols
The New project, New task, New note and New contact buttons SHALL start with a + and the Search buttons with 🔍, both decorative, with their plain names kept.

#### Scenario: Buttons
- **WHEN** a list page is shown
- **THEN** its New button reads "+ New ..." and its Search button reads "🔍 Search"
