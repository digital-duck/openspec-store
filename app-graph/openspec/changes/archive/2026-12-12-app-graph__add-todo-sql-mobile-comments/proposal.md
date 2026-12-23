## Why

A project task or a note is where a team talks about the work, and the comments are only in the web app. On the phone a user can read the task but not the discussion, or answer it. This is roadmap step 6a. Contact links are a separate change (6b) so each phone check stays small.

## What Changes

- A **Comments** section on the **project task** screen and on the **note** screen (read mode): the comments oldest first, each with its author's email, date and text; a small **+** next to the heading (the same control as elsewhere) opens a box to write a comment with Post and Cancel.
- A comment can be **deleted** where the server says so (`can_delete`: its author, or a project owner or manager), after a confirmation.
- A viewer (the server says `can_write` is false) sees the comments but no **+**.
- A 403 or 404 from the server shows its message and reloads the comments.
- **Personal tasks have no comments** (the backend has none for them; they stay the informal quick list).
- Built from the blueprint: a `comments_api` module and one shared `comment_list` block used by both screens; the two screens are regenerated to place it.

## Capabilities

### New Capabilities
- `app-graph/mobile-comments`: reading, adding and deleting comments on project tasks and notes.

### Modified Capabilities
<!-- none -->

## Impact

- `apps/todo-sql/blueprint/mobile/` (new `comments.graph.yaml`; `project_task_screen` in `project_tasks.graph.yaml` and `note_screen` in `notes.graph.yaml` place the block), `apps/todo-sql/mobile/` (generated code and tests).
- Backend endpoints used, unchanged: `GET/POST /projects/{id}/tasks/{task}/comments`, `DELETE .../comments/{comment}`, `GET/POST /notes/{id}/comments`, `DELETE /notes/{id}/comments/{comment}`.
