# Tasks

## 1. Check the approach

- [x] 1.1 With `openspec-console serve --demo`, open the Console at 390 px in a browser and try the CSS rules of design.md (hide the list column, full-width drawer, wrapping action row); record in design.md what works and anything the code reading missed

## 2. Reading and reviewing

- [x] 2.1 Add the picker to `pick()` for Specs, Changes and Decisions, following and writing `?item=`; verify with tests in `tests/test_ui_console.py` for picking, for a linked item, and for an address naming an unknown change
- [x] 2.2 Add the narrow-screen rules to `ui/shared.py`: picker shown and list hidden below 640 px, and the reverse above; wide tables and code blocks scroll in their own area; verify with a test that the rules and their container keys are on the page, and `pytest tests/test_ui_console.py` passes

## 3. Waiting requests

- [x] 3.1 Have `show_chat` return its view, show the waiting notice in the main area for the shown conversation and for other changes, hidden above 640 px, and include `pending` in `changed()` while a turn runs; verify with tests for a waiting request, another change waiting, nothing waiting, and a request arriving during a turn
- [x] 3.2 Add the drawer rules: full width when expanded, shorter transcript, wrapping action row, spaced answer buttons; verify that a long command is rendered in full with wrapping in a test, and `pytest` passes

## 4. Documentation and check on a phone

- [x] 4.1 Add "From a phone" to `docs/DEV/console-design.md` section 14 and a line to `README.md`: private-network publishing of the pages only, engine on loopback, screen lock, removing a lost phone, and that a repeat check follows a Streamlit upgrade; verify the steps match what task 4.2 did
- [x] 4.2 **(owner)** Open the Console from your phone over the private network: see the waiting notice, answer a permission request and a question, read a change's documents, approve one, lock the phone and reload; verify each works and note what does not

## Workflow follow-up

- After `verify-hosted-console` has the server running, repeat task 4.2 against the server from mobile data.
