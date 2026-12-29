# Proposal

## Why

The developer is often away from the desktop while an agent turn runs, and a turn that asks for permission or has a question waits until it is answered. The Console's pages are laid out for a wide screen: on a phone the chat and its waiting requests are in a closed drawer, and the list of changes stacks above the document being read.

## What Changes

- On a narrow screen (640 px wide or less) the Console page shows, in the main area, that a request or question is waiting, for the shown conversation and for the repo's other changes.
- On a narrow screen the Specs, Changes and Decisions views offer a compact picker in place of the list, so the picked document or decision is at the top.
- On a narrow screen the chat drawer uses the full width, so messages, commands and answer buttons are readable and easy to tap.
- Wide tables and code blocks in documents scroll inside their own area.
- The operating reference says how to open the Console from a phone over the private network, and how to remove a lost phone.

**Points where the developer must answer:** none added, changed or removed. Permission prompts and questions wait as before; they become easier to see and answer.

**Out of scope:** batch apply and archive from a phone; Settings, setup and Chat Log layouts; notifications; a separate mobile app or front end; offline use; a login; any change to the engine or the database.

## Capabilities

### New Capabilities

- `mobile-access`: using the Console from a phone to see and answer what waits and to read and review OpenSpec documents.

### Modified Capabilities

- `agent-console`: on a narrow screen the chat is a drawer over the page, and the Changes list with its batch checkboxes is replaced by a picker.

## Impact

`src/openspec_ui/ui/` (`console_page.py`, `chat_panel.py`, `shared.py`), their tests, `README.md` and `docs/DEV/console-design.md`. No new dependency. Phone access to an always-on server relies on the hosted setup, whose checks on real hardware are still open in `verify-hosted-console`; the layout work does not wait for it.
