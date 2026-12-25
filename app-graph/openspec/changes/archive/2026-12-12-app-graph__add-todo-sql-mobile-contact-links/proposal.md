## Why

The contact screen already lists the tasks and notes linked to a contact, read only, but links can be made only in the web app. A user who meets someone on the phone, or reads a task about them, cannot connect the two. This is roadmap step 6b, after comments (6a).

## What Changes

- A **Contacts** section on the **project task** screen and the **note** screen (read mode): the linked contacts (name, organisation, email and phone when known), each opening the contact when tapped, and an **Unlink** control (after a confirmation) where the server allows linking.
- A small **+** beside the heading (shown only when the server says `can_link`) opens a row with a **dropdown of the contacts that may be linked** (the server's `candidates`) and a **Link** button.
- A 403 or 404 shows the server's message and reloads the section.
- Personal tasks have no links (the backend has none for them).
- Built from the blueprint: a `links_api` module and a shared `contact_links` block used by both screens, which are regenerated to place it. The contact screen is unchanged.

## Capabilities

### New Capabilities
- `app-graph/mobile-contact-links`: linking and unlinking contacts on project tasks and notes.

### Modified Capabilities
<!-- none -->

## Impact

- `apps/todo-sql/blueprint/mobile/` (new `contact_links.graph.yaml`; `project_task_screen` and `note_screen` place the block), `apps/todo-sql/mobile/` (generated code and tests).
- Backend endpoints used, unchanged: `GET/POST /projects/{id}/tasks/{task}/contacts`, `DELETE .../contacts/{contact}`, and the same under `/notes/{id}/contacts`.
