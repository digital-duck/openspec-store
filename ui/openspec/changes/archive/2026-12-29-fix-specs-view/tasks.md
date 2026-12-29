# Tasks

## 1. The engine tells the agent the selected spec

- [x] 1.1 Add an optional typed `spec` (name, state, changes, modified_by) to `SendIn` in `api.py` and carry it through `ApiClient.chat_send` and `ChatService.send`; verify with a test that a bad `spec` is refused with a 422 and a good one reaches the service.
- [x] 1.2 In `ChatService.send`, build the note from the selected spec: `the selected spec is ... (state; changes: ...; being modified by: ...)`, no phase, and the hint to ask which change when the request needs one and several are listed; verify with a test in `tests/test_chat.py` that the prompt holds the note for a spec, for a spec with several changes, and still the change note when only a change is selected.
- [x] 1.3 Keep each name to one line and bounded: strip line breaks, limit each name and the number of changes listed; verify with a test that a name holding a newline and an instruction arrives on one line and cut to the limit.

## 2. The Specs view

- [x] 2.1 Order the specs draft, being modified, then published, each in natural name order, and select the first of the list when the address names none; verify with an AppTest that mixed states list in that order and the first draft is shown.
- [x] 2.2 Put the spec name in the light-blue box with the state and related changes to its right, sharing one helper with the Changes view; verify with an AppTest that the name is a subheader in the box and the status caption is outside it, and that the Changes view test still passes.
- [x] 2.3 Pass the selected spec from the Specs view to the chat: the header shows `Spec <name>` and its state in place of "No change selected" and no phase, and `send` carries the spec; verify with an AppTest that the sidebar header names the spec for a draft, a being-modified and a published one, and that the engine received the spec on send.
- [x] 2.4 Clear the spec when another view or a change is selected; verify with an AppTest that the header and the next message follow the change after leaving the Specs view.

## 3. Documentation and check

- [x] 3.1 Describe the Specs view and the spec context in section 14 of `docs/DEV/console-design.md`; verify the text matches the behaviour by reading it against the tests.
- [x] 3.2 Run the whole suite in the `graf` environment; verify it passes except for tests that were already skipped.

## Workflow follow-up

- Review the change (verify and review artifacts) and archive it after the project's review requirements are satisfied.
