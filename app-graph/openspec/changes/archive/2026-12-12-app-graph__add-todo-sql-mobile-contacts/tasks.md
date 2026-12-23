## 1. Blueprint
- [x] 1.1 Add `contacts.graph.yaml` (`contacts_api`, `contact_row`, `contact_fields`, `contacts_screen`, `contact_screen`, `contact_new_screen`, shared `list_filters`) with `function.calls`; move `notes_screen` onto `list_filters`; add the tab to `tabs_layout` and the routes `contact/[id]`, `contact/new` to `app_layout`; `appgraph validate` and `order`
## 2. Tests first
- [x] 2.1 Tests for `contactsApi`, `listFilters`, `contactBlocks` (row, fields with details), the list screen, the contact screen (read, use details, linked items, edit, delete, can_edit, 403) and the new screen; the Notes tests stay unchanged
## 3. Build
- [x] 3.1 Build from the blueprint in a scratch folder, copy in, run Jest and `tsc`
## 4. Docs and check
- [x] 4.1 README phone steps 53-6x, roadmap step 5, findings in design.md
- [x] 4.2 Phone check
