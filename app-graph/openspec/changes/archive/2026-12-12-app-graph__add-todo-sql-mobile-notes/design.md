## Context

Notes are one resource with a `project_id` (null for personal) and a server-computed `can_edit` (author, or a project manager). So one set of screens serves personal and project notes, unlike tasks, where the formal and informal flows differ. The Notes tab is the home; a per-project view is a scope filter, not a separate screen.

## Decisions

- **Third tab, scope filter** (user choice): All, Personal, or one project; the filter maps to `personal=true` or `project_id=<id>`. Alternative, notes only inside a project, was rejected: it hides personal notes, the main use.
- **Open the url with `Linking.openURL`** (user choice), no in-app viewer. The row shows the url as text; the note screen shows it as a tappable link.
- **New `notes` blueprint part**: `notes_api` (`src/notesApi.ts`: `listNotes(params)`, `listNoteTags`, `getNote`, `createNote`, `updateNote`, `deleteNote`), `note_row`, `note_fields` (controlled form shared by new and edit), `notes_screen` (`src/app/(tabs)/notes.tsx`), `note_screen` (`src/app/note/[id].tsx`, read and edit), `note_new_screen` (`src/app/note/new.tsx`).
- **Edit control by `can_edit`**, not by role guessing; Add is offered to everyone, and a project choice lists only projects where the user may write (owner, manager, member). A rejected save shows the server message.
- **Paging** is "Load more" while `items.length < total`; search and filters reset to the first page.
- **Contracts name every string** and the import depth of nested files (lessons from earlier builds): 'Search notes', 'Kind: <kind>', 'Tag: <tag>', 'Scope: All', 'Scope: Personal', 'Scope: <project>', 'Load more', 'Add note', 'Notes tab'.

## Risks

- Body up to 20000 characters: the note screen must scroll; the list shows a short excerpt only.
- Tags list is per user; if it fails to load the tag filter is simply empty.

## Findings from the build (2026-12-12)

- Built in three runs, 264 of 264 tests: the first stopped at `tsc` on my own test (`Linking.openURL` mocked with `true`; the type wants nothing); the second failed one test of mine ('Personal' appears in the scope chip and in the row, so it must be read inside the list). Neither run needed a contract change, and the generated code was not touched by hand.
- The contracts named every label, role, route and import depth up front, as the earlier lessons asked; the model needed 16 calls for the six new nodes plus the two layouts.
