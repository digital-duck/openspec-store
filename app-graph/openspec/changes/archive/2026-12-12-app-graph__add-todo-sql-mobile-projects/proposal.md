# Proposal

## Why

The phone app has one screen: personal tasks. The web app's front door is Projects, and notes, contacts and project
tasks all hang off them. Step 2 of the parity roadmap (see `design.md` of the archived
`app-graph__add-todo-sql-mobile-task-edit`, and `docs/DEV/readme-todo-sql.md` section 2.8) is the navigation that lets
the app grow, and the projects list and detail. It needs no backend change.

## What Changes

- The signed-in app gets a bottom tab bar: **Tasks** and **Projects**. Notes and Contacts tabs are added by their own
  changes. Sign out stays reachable from every tab.
- **Projects tab:** the user's projects with name, status, their role, open and total tasks, due date and a progress
  bar; search by words, filter by status and by role, and an "Overdue only" switch, as on the web.
- **Project detail:** name, status, description, dates, role, progress; edit (owner and manager), delete (owner, with
  confirmation, naming what is lost), create a project.
- Out of scope here: project tasks, members and roles, milestones, report and activity panels (later slices).

## Capabilities

### New Capabilities
- `app-graph/mobile-navigation`: the signed-in app's tabs and how a screen reaches its detail screens.
- `app-graph/mobile-projects`: listing, finding, viewing, creating, editing and deleting projects from the phone.

### Modified Capabilities

## Impact

- Code: `apps/todo-sql/blueprint/mobile/` gets a `projects` part (projects API, project list and detail screens, form,
  progress bar), a `screen_header` component in `shell`, and a changed layout contract: routes move under a `(tabs)`
  group. The app is regenerated with `appgraph build`; the tests move to the new paths.
- Backend and web app: none. API used: `GET/POST /projects`, `GET/PUT/DELETE /projects/{id}`, `GET /reports/projects`.
- The tasks screen's file moves from `src/app/index.tsx` to `src/app/(tabs)/index.tsx`; the URL stays `/`.
