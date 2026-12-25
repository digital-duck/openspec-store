## Why

Contacts (people and organisations, each with emails, phones, addresses and web addresses) exist only in the web app. On a phone they are the most natural thing to look up and use: tap a number to call, an email to write. This is roadmap step 5. Linking contacts to tasks and notes, comments and activity come later (step 6).

## What Changes

- A fourth tab, **Contacts**, listing the contacts the user can see (own personal ones and those of their projects) by name, with kind (person or organisation), organisation and job title, tags, paging ("Load more"), a search box, a kind filter, a tag filter and a scope filter (All, Personal, one project).
- A contact screen to read a contact: name, kind, organisation, job title, tags, project or "Personal", notes, its details (email, phone, address, url, each with its label), and, read only, the tasks and notes linked to it, which open when tapped. A phone opens the dialler, an email the mail app and a url the browser (`Linking.openURL` with `tel:`, `mailto:` or the address).
- Add a contact (kind, name, organisation, job title, notes, tags, any number of details, personal or into a project where the user may write); edit or delete one when the server says `can_edit`. A contact never changes project.
- **Shared filters:** the scope and tag choices the Notes tab already has move into a shared block (`list_filters`) that Notes and Contacts both use; the Notes screen is regenerated onto it and its behaviour and tests do not change.
- Built from the blueprint: a `contacts` part (`contacts_api`, `contact_row`, `contact_fields`, `contacts_screen`, `contact_screen`, `contact_new_screen`) and the shared `list_filters` node; the tabs layout and app layout gain one tab and two routes.

## Capabilities

### New Capabilities
- `app-graph/mobile-contacts`: listing, searching, filtering, reading, creating, editing and deleting contacts, and using their details.

### Modified Capabilities
<!-- none: Notes behaviour is unchanged -->

## Impact

- `apps/todo-sql/blueprint/mobile/` (new `contacts.graph.yaml`; `notes.graph.yaml` uses the shared filters; `tabs_layout` and `app_layout` gain a tab and two routes), `apps/todo-sql/mobile/` (generated code and tests).
- Backend endpoints used, unchanged: `GET/POST /contacts`, `GET/PATCH/DELETE /contacts/{id}`, `GET /contacts/tags`, `GET /projects`. Not used yet: the `organisation` filter (search already finds it) and the link endpoints.
