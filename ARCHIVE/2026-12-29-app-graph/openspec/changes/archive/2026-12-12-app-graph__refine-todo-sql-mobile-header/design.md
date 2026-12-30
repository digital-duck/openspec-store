## Context

`ScreenHeader` (title and Sign out) is on all four tabs, so one change there serves all. The user id is not kept anywhere in the app today, only the token.

## Decisions

- **`ScreenHeader` gets an optional add control**: `onAdd` and `addLabel`; it draws a small round '+' after the title with `accessibilityLabel` = `addLabel`. Screens keep their old labels ('New project', 'Add note', 'Add contact'), so their tests find the control the same way.
- **Tasks: the + toggles the quick-add row** (hidden at first, label 'Add task'); after an accepted add the row is cleared and closed. Alternative, a separate New task screen, rejected: a quick list should stay quick.
- **Email in the auth state**: `auth_state` fetches `getMe()` when the status becomes signedIn and exposes `email` (null until known or when the call fails; cleared on sign out). Alternative, storing the email at sign-in, rejected: a restored session would have none.
- **Logoff** is the new text and accessibilityLabel; behaviour unchanged.
- **Scope choices removed**, not restyled: the user asked for it. They could return later as a compact dropdown; `scopeQuery` and `ScopeFilter` are deleted now so no dead code is generated.
- **Notes and Contacts keep the rule** that a list screen shows no text beyond its contract's.

## Risks

- Tests that press 'Sign out' or type into the task add row need the new label and the + step; they are updated first.

## Findings from the build (2026-12-12)

- Built in four runs, 340 of 340 tests. Failures were all in my own tests (a text that matched twice: the done-task tick shares ✅ with a tab icon), never in a contract.
- A risk found while planning: a header that asks the server who is signed in would send a real request from every test, and with a backend running locally a stored test token would get a 401 and sign the test out. Fix: `tests/setup.ts` (jest `setupFilesAfterEnv`) mocks `getMe` for every suite.
- The first blueprint script run stopped half way on a wrapped line, which left three files changed and four not; the next run finished the rest. Applying a multi-file blueprint edit should be checked with `git diff --stat` before building.
- The user's screenshot found three things no test had: the scope boxes were far too tall, the add button took a whole row, and the default tab icon was a missing glyph on a real phone. Layout and fonts are only judged on a device; the phone check stays part of every change.
