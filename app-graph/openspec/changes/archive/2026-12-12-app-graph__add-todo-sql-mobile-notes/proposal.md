## Why

Notes (note, article, video, book, link) exist only in the web app. They are where ideas, reading and references are kept, personal or for a project. This is roadmap step 4. Comments and links on notes come later (step 6).

## What Changes

- A third tab, **Notes**, listing the notes the user can see (own personal notes and those of their projects), newest first, with paging ("Load more"), a search box, a kind filter, a tag filter and a scope filter: All, Personal, or one project.
- A note screen to read a note: kind, title, author, url, tags, project (or "Personal"), body. A url is tappable and opens in the phone's browser (`Linking.openURL`); no in-app viewer.
- Add a note (kind, title, body, url, author, tags; personal, or into a project where the user may write) and edit or delete one when the server says `can_edit`. A note never changes project.
- A 403 or 404 from the server shows its message and reloads, as on the project screens.
- Built from the blueprint: a `notes` part (`notes_api`, `note_row`, `note_fields`, `notes_screen`, `note_screen`, `note_new_screen`); the tabs layout and app layout gain one tab and two routes.

## Capabilities

### New Capabilities
- `app-graph/mobile-notes`: listing, searching, filtering, reading, creating, editing and deleting notes.

### Modified Capabilities
<!-- none -->

## Impact

- `apps/todo-sql/blueprint/mobile/` (new `notes.graph.yaml`; `tabs_layout` and `app_layout` gain a tab and two routes), `apps/todo-sql/mobile/` (generated code and tests).
- Backend endpoints used, unchanged: `GET/POST /notes`, `GET/PATCH/DELETE /notes/{id}`, `GET /notes/tags`, `GET /projects` (to scope and to choose where a new note goes).
