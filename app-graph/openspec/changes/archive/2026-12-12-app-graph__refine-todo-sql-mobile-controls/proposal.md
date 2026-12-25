## Why

The phone check of the refined header showed the list screens are still tall: every filter is a row of buttons (status, role, kind, tag). Dropdowns say the same in one line. Two other details: the search emoji should sit on the right like the + after the title, and the Back and Tasks buttons on a project looked greyed out.

## What Changes

- **Filters become dropdowns**, one shared `Dropdown` block: a compact button showing "<Label>: <choice> ▾" that opens a list of choices.
  - Tasks and project tasks: **Status** (All, Backlog, In progress, Done).
  - Projects: **Status** (Any, Planned, Active, On hold, Done, Archived) and **Role** (Any, Owner, Manager, Member, Viewer).
  - Notes: **Type** (All, note, article, video, book, link) and **Tag** (All tags and the user's tags).
  - Contacts: **Type** (All, person, organisation) and **Tag**.
  - The checkboxes (Show done, Assigned to me, Overdue only) stay as they are.
- **The search emoji moves to the right** of the input, like the + after a title.
- **Blue buttons**: a shared `ActionButton` (blue background, white text) replaces the grey Back button on the project, project tasks, note and contact screens and the grey Tasks button on the project screen.
- The unarchived change `app-graph__refine-todo-sql-mobile-header` is edited for the search emoji position (its spec is not archived yet).

## Capabilities

### New Capabilities
<!-- none -->

### Modified Capabilities
- `app-graph/mobile-navigation`: filters are dropdowns; primary buttons are blue.

## Impact

- `apps/todo-sql/blueprint/mobile/` (`list_blocks`: `dropdown`, `action_button`, `search_box`, `list_filters`; `task_blocks`: `task_filters`; the tasks, projects, project tasks, notes and contacts screens), `apps/todo-sql/mobile/` (generated code and tests).
- No backend change.
