## Why

The first phone check of Notes and Contacts (screenshot of the Contacts tab) showed wasted space: the scope choices (All, Personal, one per project) render as three tall boxes under the kind row, and the Add button sits below the filters. Every list screen should spend its top on the title and one small add control, and the header should say who is signed in.

## What Changes

- **One header for every tab** (`ScreenHeader`): the title, then a small round **+** button right after it (the add control of that tab), and on the right the signed-in user's email above a **Logoff** link (renamed from Sign out).
- The **+** replaces the big add controls: 'New project' on Projects, 'Add note' on Notes, 'Add contact' on Contacts (each keeps its accessibility label), and on Tasks it shows or hides the quick-add row ('What needs doing?' and Add), which starts hidden.
- **Scope choices removed** from Notes and Contacts (All, Personal, one per project); each row still shows its project or Personal, and search still finds notes and contacts. The tag choice stays (it is hidden when there are no tags). `list_filters` keeps only `TagFilter`.
- **Tab icons**: the default tab icon (a font glyph some phones lack, shown as a crossed box) is replaced by an emoji per tab.
- **One search box everywhere**: Tasks, Projects, Notes and Contacts use the same `SearchBox` (a 🔍 emoji at the right of the input, same border and size); the Tasks search box looked different from the others.
- The signed-in user's email comes from `GET /auth/me`, fetched once after sign-in or after a stored session is restored; if the call fails, the header just shows no email.
- The unreleased changes `app-graph__add-todo-sql-mobile-notes` and `app-graph__add-todo-sql-mobile-contacts` are edited too (their scope scenarios are dropped), since they are not archived yet.

## Capabilities

### New Capabilities
<!-- none -->

### Modified Capabilities
- `app-graph/mobile-auth`: sign out is labelled Logoff and the user's email is shown.
- `app-graph/mobile-navigation`: Logoff and the email on every tab; the add control in the header; an emoji icon per tab; the same search box on every list.
- `app-graph/mobile-personal-tasks`: the quick-add row is shown from a + control.

## Impact

- `apps/todo-sql/blueprint/mobile/` (`shell`: `screen_header`, `auth_state`; `auth`: `auth_api` gains `getMe`; `tasks`, `projects`, `notes`, `contacts` screens; `list_blocks`), `apps/todo-sql/mobile/` (generated code and tests).
- Backend endpoint used, unchanged: `GET /auth/me`.
