## Why

The phone app got icons on its tabs and controls and a compact search layout; the web app still looked different. This records the web changes made after phone testing, so both clients follow the same rules, and so the web layout (checked in a real browser after a first attempt that passed unit tests but looked wrong) is a durable requirement.

## What Changes

- The web sidebar shows the phone's tab emojis (Projects 📁, Tasks ✅, Notes 📝, Contacts 👤), decorative, before the plain names.
- The New project, New task, New note and New contact buttons start with a **+**, and the Search buttons with 🔍.
- Search forms on Projects, Tasks, Notes, Contacts and Users: the Words box, the Search button below it (only as wide as its label), then the filters (dropdowns and checkboxes) in a row below. On Contacts, Organization sits beside Words and the form is in a white card like the other pages.
- Tasks lose the Show done checkbox: finished tasks are hidden unless the Status is Done.
- The web spells the visible word Organization (with a z).

## Capabilities

### New Capabilities
- `app-graph/web-navigation`: icons on the web sidebar and its controls.
- `app-graph/web-search-forms`: how the web list pages lay out their search and filters.

### Modified Capabilities
<!-- none -->

## Impact

- `apps/todo-sql/blueprint/frontend/` (shell, projects, tasks, notes, contacts contracts and the shared styles) and `apps/todo-sql/frontend/` (generated code and tests, 287 tests). No backend change.
