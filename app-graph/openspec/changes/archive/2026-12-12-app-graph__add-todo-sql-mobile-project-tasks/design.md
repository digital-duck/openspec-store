## Context

The personal task screens (`tasks_screen`, `task_edit_screen`) already cover title, description, status, priority, due date, search and filters, but call `/tasks` and have no assignee, milestone or tags. A project task has the same core fields plus those three and lives under `/projects/{id}/tasks`.

## Decisions

- **Informal vs formal.** Personal tasks stay a quick list: add with a title, tick, edit the basics. Project tasks carry the formal fields and the role rules. This is the line between the two screens; a feature goes to the project side when it concerns a team.
- **Shared blocks, separate screens.** `task_blocks` holds `task_row`, `task_core_fields` and `task_filters`. Both screens compose them. Not a mode flag on one screen: the API, the extra fields and the roles differ. The personal screens are refactored onto the blocks first (task 1), guarded by their 72 existing tests, before the project screens are built on the same blocks.
- **Own API module** (`project_tasks_api`): the endpoints and the role rules differ. `DueDateField` and the labels are reused.
- **Routes** `project/[id]/tasks` (list) and `project/[id]/task/[taskId]` plus `.../task/new`: nested under the project so Back returns naturally. The layout gains these three routes in the signed-in guard.
- **Pickers** for assignee and milestone are radio rows (`accessibilityRole 'radio'`) built from `listMembers` and `listMilestones`, with a 'None' choice; tags are a comma-separated text field (the server trims and de-duplicates).
- **Filters** client-side, as on the Projects tab.
- **Contracts name every string, role and import depth** (lessons from the projects build); `(group)` and bracket folders count for relative imports.

- **Move to project** lives on the personal edit screen (the informal side) and reuses `projects_api.listProjects`, keeping roles owner, manager and member; the call is the existing personal `PATCH` with `project_id` (so `tasksApi` gains `moveTaskToProject`). A later follow-up may add moving several tasks at once.

## Out of scope (change 3b)

Dependencies as a picker, moving several tasks at once, and the task board.

## Risks

- Refactoring the personal screens onto the blocks can regress them; their tests (72) and the earlier phone steps 1-16 are the guard, and the refactor is built and checked before project tasks start.

## Findings from the shared-blocks build (2026-12-12)

- The refactor held: the 72 personal-task tests passed unchanged on the regenerated screens (blocks built from contracts that carried the old strings word for word). 168 of 169 on the first build, 13 model calls; the one failure was my test (a second `render` in the same test replaces `screen`), fixed by splitting it. Final: 170 tests, `tsc` clean.
- Keeping search in each screen (not in `task_filters`) kept the refactor small; the 300 ms debounce can move into a shared block later if the project list repeats it.

## Findings from the project tasks build (2026-12-12)

- First build: 210 of 218, 15 model calls. All 8 failures were in my tests, none in generated code: seven started a screen by URL and expected `router.back()` to leave it (there is no history to go back to; reach the screen from the list), one expected a client-side filter to reload the list. After fixing them, one real ambiguity remained: "when nothing differs it sends nothing" did not say whether Save then goes back. The personal edit screen goes back, so the project one now says so. Second build: 218 of 218, 2 model calls. `tsc` clean.
- "Assigned to me" needs no user id on the phone: the server's `GET /tasks?assigned_to_me=true&project_id=<id>` already answers it.
- `project/[id].tsx` next to a `project/[id]/` folder works in Expo Router (the file is the folder's index); phone-check step 37 is the first real device use of it.
