# Design

## Context

Slice 1 (`app-graph/mobile-auth`, `app-graph/mobile-personal-tasks`) is one list screen under an Expo Router auth guard
with a single API client. The server already supports everything here: `PATCH /tasks/{id}` takes a partial body
(`title`, `description`, `status`, `priority`, `due_date`; `due_date` may be null to clear it) and `GET /tasks` takes
`personal`, `status` and `q`. Personal tasks have no assignee, milestone or tags, so the edit form omits them.
See proposal.md for why.

## Goals / Non-Goals

**Goals:**
- Edit a personal task completely, in a way later screens (project tasks) can reuse.
- Search and status filter backed by the server, so the phone and the web app agree.

**Non-Goals:**
- Moving a personal task into a project (needs the project list; belongs to the Projects slice).
- Tags, assignee, milestone, dependencies, comments, contact links (project and later slices).
- Offline editing, optimistic updates, new backend routes.

## Decisions

- **Blueprint first; code is generated (decided with the user, 2026-12-12).** Every mobile feature from here on is a
  node in a `.graph.yaml` and `appgraph build` writes the code, as for the web frontend. The slice-1 hand-written code
  is regenerated from the blueprint in this change on purpose: it is the first real build of a `react_native_expo`
  component with a router, so it stress-tests the framework. The hand-written tests stay as the acceptance suite
  (`verification:`), updated first for the behavior this change adds. The old code stays in git history.
- **Modular blueprints, like the web frontend.** `mobile/app.graph.yaml` becomes an entry graph with `parts:`:
  `shell` (HTTP client, token storage, auth state, root layout), `auth` (auth API, sign-in screen), `tasks` (tasks API,
  labels, list and edit screens). Later slices add `projects`, `notes`, `contacts` parts without touching the others.
  The single `api.ts` splits into `http.ts` (request, `ApiError`, the 401 hook, the URL rule) and one API module per
  feature (`authApi.ts`, `tasksApi.ts`), so a feature's calls live in that feature's graph.
- **The `react_native_expo` tech profile is updated first**: it now allows Expo Router (`src/app/` routes, nested
  routes such as `task/[id]`), feature modules, and the packages this app uses, instead of "one screen, no router".
- **Build into a redirect folder first**, compare, then copy over `apps/todo-sql/mobile/`, so a failed build never
  leaves the app half-written.
- **Edit on its own route (`task/[id]`), not inline.** A phone has no room for the web app's in-place form. A route
  gives a back button, keeps the list screen simple, and the same screen later serves project tasks. Alternative: a
  modal on the list screen, which is lighter now but is rebuilt when project tasks arrive.
- **The edit screen finds its task in `GET /tasks?personal=true` (there is no per-task GET) and saves with `PATCH`.** It sends
  only fields that differ from what was loaded (the web app does the same), so an edit does not overwrite a change made
  elsewhere in a field the user did not touch. If the task is not in the result, the screen closes (it was deleted elsewhere).
- **Search and status go to the server** (`q`, `status`), with the search box debounced. Alternative: filter on the
  phone, rejected because the server's matching defines what "match" means and the list may grow.
- **"Show done" is a client-side switch** like the web app: the list is fetched without a status and done tasks are
  dropped unless the switch is on or the status filter is Done.
- **Due date entry:** a native date picker (`@react-native-community/datetimepicker`, bundled with Expo SDK 58) with a
  Clear action; it produces `YYYY-MM-DD`. Alternative: a typed text field, rejected as error-prone on a phone.
- **Overdue** compares the due date with the phone's local date and ignores done tasks.
- **Priority** is shown and chosen as High, Normal, Low (the server's 1, 2, 3), the same names as the web app.

## Roadmap (parity with the web app, what makes sense on a phone)

Decided with the user: parity for what suits a phone; no offline until the backend is deployed to the cloud.

1. This change: edit, search and filter for personal tasks.
2. Tab bar (Projects, Tasks, Notes, Contacts) and the Projects list and detail: create, edit and delete a project,
   members and roles, milestones, report as a progress bar.
3. Project tasks with roles and 403 handling, the same edit screen, status filter in place of the board, tags,
   assignee, milestone, dependencies as a picker, moving a personal task into a project.
4. Notes (five kinds, tags, personal or project).
5. Contacts (person or organisation, detail rows, tags, personal or project).
6. Comments and contact links on tasks and notes; project activity.
Left to the web app for now: Users and Data (admin), the board and timeline views, the burndown chart.
Later, after cloud deployment: offline use, then a release build.

## Risks / Trade-offs

- [Partial `PATCH` sends only changed fields] -> a stale form can still overwrite a field the user did change; same as
  the web app and acceptable for one user.
- [A task opened from a stale list may be gone] -> the 404 path closes the screen and removes it.
- [Date picker is a native module] -> it ships in Expo Go for SDK 58; confirm in the first task, and fall back to a
  typed `YYYY-MM-DD` field with validation if it does not.
- [Debounced search adds requests] -> wait about 300 ms and ignore out-of-date responses.

## Findings from the first regeneration (2026-12-12)

- **Acceptance tests expose loose contracts.** The first build passed 22 of 39 tests: the generated screens were
  reasonable but used different words ('Tasks' for 'My tasks', 'New task' for 'What needs doing?') and invented a
  route from the profile's example. A contract must state every user-visible string, role, label and route the tests
  rely on. After sharpening the layout, sign-in and tasks-screen contracts, all 39 passed (5 model calls; 5 of 8 nodes
  came from the cache).
- **A single-component build with `--output-dir` writes straight into that folder and does not seed the scaffold**
  (tests, `package.json`, lockfile, `app.json`, `tsconfig.json`, `assets`); seeding happens only for a whole-system
  build. Copy the scaffold in first, or build in place.
- **`config.ts` is generated from `settings.yaml`** for the mobile component and nothing imports it yet.
- The module split changed the test files' import paths (`api` into `http`, `authApi`, `tasksApi`); behavior and
  assertions are the slice-1 ones.
