## Context

Contacts mirror notes: one resource with `project_id` (null for personal) and a server-computed `can_edit`, so one set of screens serves personal and project contacts. What is new is the list of **details** (kind, label, value; up to 20) and the use of a detail (dial, mail, browse).

## Decisions

- **Fourth tab** (Tasks, Projects, Notes, Contacts), like the web app; four fit a phone's tab bar.
- **Shared filters now, not later**: Notes already has the scope and tag choices, Contacts needs the same, and the earlier framing (shared blocks, separate screens) applies. `list_filters` (`src/components/ListFilters.tsx`) exports `ScopeFilter` and `TagFilter`; the Notes screen's contract is changed to compose them with the same labels, and its 40-odd tests stay as they are.
- **Details editor inside `contact_fields`**: one row per detail with the kind as radios, a label and a value input and a Remove button, plus an 'Add detail' button; blank-value rows are dropped on save (the server rejects blanks). Kind and value problems (a bad email or phone) are the server's, shown as its message, as everywhere else.
- **Using a detail**: phone opens `tel:<value>`, email `mailto:<value>`, url the address, an address is shown as text only; a rejection of `Linking.openURL` is ignored.
- **Linked tasks and notes are read only** here (open on tap: a task goes to `project/<project_id>/task/<id>`, a note to `note/<id>`); creating links is step 6.
- **New `contacts` blueprint part**: `contacts_api` (`src/contactsApi.ts`), `contact_row`, `contact_fields`, `contacts_screen` (`src/app/(tabs)/contacts.tsx`), `contact_screen` (`src/app/contact/[id].tsx`), `contact_new_screen` (`src/app/contact/new.tsx`).
- **Contracts name every string** and the import depth of nested files (lessons from earlier builds).

## Risks

- Changing the Notes screen to use the shared filters could break it; the build runs its existing tests, and a failure is fixed in the contract, not by hand.
- A contact's details change as a whole (the server replaces the list), so the screen sends `details` only when they differ from the loaded ones.

## Findings from the build (2026-12-12)

- Built in four runs, 322 of 322 tests (264 earlier tests stayed green with Notes moved onto the shared filters). The first failed one Notes test: the regenerated Notes screen added a date to the total text. Later runs showed the same habit in other places (an accessibility label and hint with a date, an 'As of <date>' text).
- Cause: the screens listed `labels` in `composed_of`, which exports `today()`, so the model felt invited to use it. Fix, all in the blueprint: `labels` removed from the four notes and contacts screens, a rule that a list screen has no visible text, label or hint beyond the contract's, and "exactly" on the total text. Lesson: `composed_of` is read as a suggestion to use the dependency, so list only what the node needs, and a contract that names every string should also say that nothing else is shown.
