# Proposal

## Why

The phone app can add, finish and delete a personal task but not change one: a typo, a due date or a priority cannot be
edited, and the list cannot be searched or filtered. This is the first gap between the mobile app and the web app, and
the smallest to close. It needs no new navigation and no backend change, so it is slice 2 of the plan to bring the app
to parity with the web app, in what makes sense on a phone (see Roadmap in design.md). Offline use waits until the
backend is deployed to the cloud.

## What Changes

- A task can be opened from the list and edited: title, description, status (backlog, in progress, done), priority and
  due date, with a Save and a Cancel.
- The list can be searched by text and filtered by status; done tasks are hidden by default and can be shown.
- The list shows each task's priority and due date more clearly (overdue is marked).
- No backend change: it uses `PATCH /tasks/{id}` and `GET /tasks` with `q` and `status`.

## Capabilities

### New Capabilities

### Modified Capabilities
- `app-graph/mobile-personal-tasks`: adds requirements to edit a personal task and to search and filter the list.

## Impact

- Code: `apps/todo-sql/mobile/` (a task edit screen, search and filter controls, the API client's update call and list
  parameters, tests). The blueprint's `mobile` component gains the screen and the `PATCH /tasks/{id}` contract.
- Backend, web app: none. Dependencies: none expected.
