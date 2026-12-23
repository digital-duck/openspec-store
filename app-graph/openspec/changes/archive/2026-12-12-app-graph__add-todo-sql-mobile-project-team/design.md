## Context

The detail screen (`project/[id].tsx`) already loads the project and its progress and gates Edit and Delete by role. Members and milestones are independent lists with their own endpoints, so they are separate components with their own loading, not more state in the screen.

## Decisions

- **New `team` blueprint part**: `team_api` (members and milestones calls), `member_list`, `milestone_list`; each list takes `projectId` and `role` and loads itself. `project_detail_screen` only places them under the fields.
- **Role rule once**: lists show controls when `role` is owner or manager; the owner role can be granted only by an owner (the server enforces it; the form hides Owner for managers).
- **Contracts name every string** (lesson from earlier builds): labels 'Add member', 'Member email', 'Remove <email>', 'Add milestone', and the import depth of nested files.
- **Date field reuse**: milestone due date uses `DueDateField` with label 'milestone due date'.

## Risks

- Removing the last owner or oneself is refused by the server; the UI shows the server's message rather than pre-checking.

## Findings from the build (2026-12-12)

- First build passed: 150 of 150 tests, 4 model calls (three new nodes and the detail screen). The contracts stated every label, role and import depth up front, which the projects build had to learn the hard way.
- Screens that reach the detail screen (projects list, tabs, create) needed `teamApi` mocked in their tests, or the real fetch would run; this is a test-side cost of composing components that load themselves.
