## Why

Projects on the phone now show their team and milestones, but not the work itself. A project's tasks (assignee, milestone, tags) are the core of a project and exist only in the web app. This is roadmap step 3, first half. Task dependencies stay for a following change (3b) so each phone check stays small.

## What Changes

- **Move a personal task into a project** (jot an idea first, form the project later, no retyping): a 'Move to project' control on the personal task edit screen lists the projects where the user may write (owner, manager, member) and sends `project_id` with the existing `PATCH /tasks/{id}`. The task leaves the personal list and shows under that project's tasks.
- **Framing.** Personal tasks are an informal quick list for one person; project tasks are the formal work of a team (assignee, milestone, tags, roles). They stay separate screens with separate API modules, built from **shared blocks** so a field or a row is written once.
- **Shared blocks** (new nodes, used by both): `task_row` (one task's line), `task_core_fields` (title, description, status, priority, due date) and `task_filters` (status choice, with a place for extra filters). The personal screens are regenerated to use them; their behaviour and tests do not change.
- A **Tasks** screen for one project (`project/[id]/tasks`), opened from a "Tasks" button on the project screen: list with status, priority, assignee, milestone, tags and due date; filter by status and "mine" (assigned to me).
- Add a task to the project (title, description, status, priority, assignee from the members, milestone, tags, due date), edit it, delete it. Owner, manager and member may write; viewer sees the list only.
- A 403 from the server (role changed since the screen loaded) shows its message and reloads, as on the project screen.
- Built from the blueprint: a `task_blocks` part (the shared blocks) and a `project_tasks` part (`project_tasks_api`, `project_tasks_screen`, `project_task_screen`); the project screen gains one button.

## Capabilities

### New Capabilities
- `app-graph/mobile-project-tasks`: listing, filtering, creating, editing and deleting a project's tasks by role.

### Modified Capabilities
<!-- none -->

## Impact

- `apps/todo-sql/blueprint/mobile/` (new `task_blocks.graph.yaml` and `project_tasks.graph.yaml`; `tasks.graph.yaml` uses the shared blocks; `project_detail_screen` gains the button; `app_layout` gains two routes), `apps/todo-sql/mobile/` (generated code and tests).
- Backend endpoints used, unchanged: `GET/POST /projects/{id}/tasks`, `PATCH/DELETE /projects/{id}/tasks/{task_id}`, `GET /projects/{id}/members`, `GET /projects/{id}/milestones`.
