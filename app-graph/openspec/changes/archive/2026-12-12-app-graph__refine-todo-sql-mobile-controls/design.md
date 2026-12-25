## Context

The filters are rows of Pressable chips in four places (`task_filters`, the projects screen, the notes and contacts screens, and `TagFilter`). Each wraps onto several lines, and the project screen's two radio rows plus a checkbox take a third of the screen.

## Decisions

- **One `Dropdown` block, written by hand-free generation, no new package**: a trigger button plus a `Modal` with the choices. `@react-native-picker/picker` was considered and rejected: a new native dependency for one control, and a modal list is easy to test (the choices exist in the tree only while it is open).
- **Trigger text "<Label>: <choice> ▾"** with `accessibilityLabel` = the label ('Status', 'Role', 'Type', 'Tag'), so tests and screen readers find it by name; the choices are `radio` roles inside the modal, labelled with their own text.
- **Labels the user chose**: 'Any' for projects (status, role), 'All' for tasks, notes and contacts, kinds as the server names them (note, article, video, book, link; person, organisation), 'In progress' for the task status.
- **Checkboxes stay checkboxes**: Show done, Assigned to me and Overdue only are on-off switches, not choices.
- **`ActionButton` for the primary actions** only where asked (Back everywhere it appears, Tasks on the project screen); Save, Cancel, Edit and Delete keep their look for now.
- **Search emoji right**: only `SearchBox` changes.

## Risks

- About 60 filter assertions in existing tests (radio chips) become "open the dropdown, then choose"; they are rewritten first.
- A `Modal` in Jest: the choices render only while `visible`; if that misbehaves the Dropdown test shows it before any screen does.

## Findings from the build (2026-12-12)

- Built in three runs, 348 of 348 tests (the Notes, Contacts, Tasks and Projects tests had about 30 filter assertions rewritten first).
- The first run failed 22 tests for three reasons: the model left a markdown fence at the end of the contact screen file (so Jest could not parse it, which also failed every test that opens that screen); two of my own queries (`getAllByRole('radio')` with no name) timed out inside a Modal; and the regenerated project tasks screen cleared a 403 message when it reloaded, which the contract had not forbidden. Fixes: a contract line saying the file is plain source with no fences, a contract line that a reload must not clear the 403 detail, and name-based queries in my tests.
- Lesson: when a contract says "shows its detail and reloads", say what the reload must leave alone. A regeneration for an unrelated reason (here, swapping the Back button) is enough to flip an unstated behaviour.
