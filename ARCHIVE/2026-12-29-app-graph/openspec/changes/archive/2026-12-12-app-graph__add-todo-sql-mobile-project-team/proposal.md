## Why

The mobile Projects tab lists, shows, creates, edits and deletes projects, but a project is a team effort: its members, their roles and its milestones live only in the web app. The roadmap's step 2b brings them to the phone so a project can be run from it.

## What Changes

- Project detail gains a **Team** section: members with their roles; owners and managers add a member by email, change a role, or remove a member.
- Project detail gains a **Milestones** section: each milestone with its due date and "<done> of <total> tasks"; owners and managers add, rename, re-date and delete milestones.
- The progress report on the project screen shows overdue count and percent done (the bar already exists).
- Built from the blueprint: a `team` part (`team_api`, `member_list`, `milestone_list`), wired into `project_detail_screen`. No backend change: the endpoints exist.

## Capabilities

### New Capabilities
- `app-graph/mobile-project-team`: members, roles and milestones on the project screen, by role.

### Modified Capabilities
<!-- none: mobile-projects keeps its requirements; the detail screen only gains sections -->

## Impact

- `apps/todo-sql/blueprint/mobile/` (new `team.graph.yaml`; `project_detail_screen` composes the new components), `apps/todo-sql/mobile/` (generated code and tests).
- Backend endpoints used, unchanged: `GET/POST /projects/{id}/members`, `PUT/DELETE /projects/{id}/members/{user_id}`, `GET/POST /projects/{id}/milestones`, `PUT/DELETE /projects/{id}/milestones/{id}`.
