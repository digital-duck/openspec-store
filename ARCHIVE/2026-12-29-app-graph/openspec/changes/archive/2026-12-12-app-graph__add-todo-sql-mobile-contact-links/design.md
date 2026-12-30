## Context

The server's link list answers `can_link`, the linked `items` and the `candidates` (contacts that may be linked and are not yet), so the picker needs no second request and the phone repeats no visibility rule.

## Decisions

- **One block, two targets**, as for comments: `contact_links` takes the same `target` shape and loads its own data; `links_api` (`src/linksApi.ts`): `listLinks(target)`, `linkContact(target, contactId)`, `unlinkContact(target, contactId)`. It may share the target type with `comments_api` by importing it (type only).
- **Picker is a dropdown** (the shared `Dropdown`): label 'Contact', options the candidates by name, with a first option 'Choose a contact' (value ''); **Link** does nothing until one is chosen.
- **The + control** (user decision) opens the picker row and shows only when `can_link` is true.
- **Confirmation before unlink** (user decision): `Alert.alert('Unlink contact', 'Unlink "<name>"?', [Cancel, Unlink])`.
- **Open on tap**: a linked contact navigates to the route `contact/<id>`.
- **Placement** after the comments block (or after the fields, if comments are not built yet): below the buttons on the project task screen; read mode only on the note screen.
- The 403 detail stays shown after the reload (per the earlier finding).

## Risks

- Same screens as the comments change: build comments first, so each phone check shows one new thing.
- `candidates` can be long; the dropdown list must scroll.

## Findings from the build (2026-12-13)

- Built on top of comments: first run 359 of 387, all 28 failures in two suites of mine whose `resetAllMocks()` removed the default `listLinks` mock (the generated code was untouched); fixed in the tests, 387 of 387 with no rebuild.
- `tsc` (not Jest) caught a type error the tests could not: the regenerated project task screen trimmed `due_date` as if it were always a string. Fixed by a contract line that it is a string or null. Run `npm run build` after every copy-in; a green Jest run is not enough.
- Phone check, first report: "fail to add contact". Cause: the dev data had only personal contacts, and the server offers a project task or note only that project's contacts, so the picker was empty and silent. Added a visible explanation when there are no candidates (389 tests). The scope rule itself is unchanged (project members must not see someone's personal contacts).
