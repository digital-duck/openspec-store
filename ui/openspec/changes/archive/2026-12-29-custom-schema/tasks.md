## 1. Schema

- [x] 1.1 Fork `spec-driven` into the `ui` store as `spec-driven-verify`; verify `openspec schema validate` and that `openspec schemas --store ui` lists it (if a store schema is not found, stop and ask)
- [x] 1.2 Add the optional `explore`, `verify` and `review` artifacts with templates and instructions, and the hand-off sentence in `apply`; the verify template follows the guides in `tests/verify_tasks/`; verify with a throwaway change that it is complete for apply and archive without any of them
- [x] 1.3 Set `schema: spec-driven-verify` in the store's `config.yaml`; verify a new change gets it from the code repo, and `add-pi-agent` still validates

## 2. Record the document (in `zinet`)

- [x] 2.1 In the `zinet` store add a change for the `openspec-reading` requirement; verify `openspec validate --strict`
- [x] 2.2 Add `verify` and `review` to the documents `zinet` reads and raise its version; verify `zinet`'s tests, with one for a change holding both

## 3. Console

- [x] 3.1 Make `verify` and `review` approvable; verify `pytest tests/test_decisions.py` with sign-off, a later edit, and an archived unsigned change
- [x] 3.2 Show the verify and review tabs after tasks, with "Sign off" and "Signed off" on verify; verify `pytest tests/test_ui_console.py` with and without the files
- [x] 3.3 Describe the hand-off and the review in `README.md` and section 14 of `console-design.md`; verify the names match the code

## 4. Check

- [x] 4.1 Run `pytest`; verify no new failures against the run before this change
- [x] 4.2 Write `verify.md` for this change from the new template; verify it covers task 4.3
- [x] 4.3 (owner) Read this change's verify tab in the Console, follow it and sign off; verify the entry in `decisions.yaml`

## 5. Security assessment and review

- [x] 5.1 Add the `security` artifact and template, make `tasks` depend on it, and check that `openspec status` lists it as needed for a new change; add reviewer and commits to the `review` instruction and template; verify `openspec schema validate` and, on a throwaway change, that apply and archive work without `security.md`
- [x] 5.2 Add `security` to the documents `zinet` reads and to its change; verify `zinet`'s tests and `openspec validate --strict`
- [x] 5.3 Make `security` approvable and show its tab last; verify `pytest tests/test_decisions.py tests/test_ui_console.py`
- [x] 5.4 Describe it in `README.md` and section 14 of `console-design.md`; verify `pytest` has no new failures
- [x] 5.5 Revise `verify.md` to cover the security tab before task 4.3 is done; verify it names task 4.3

- [x] 5.6 Record git `user.name` as who approved when `OPENSPEC_UI_USER_ID` is not set; verify `pytest tests/test_decisions.py` with the variable set, with a git name and with neither

## 6. Delta specs

- [x] 6.1 Show a change's delta specs under one `specs` tab with a dropdown; verify `pytest tests/test_ui_console.py` with two deltas

## Workflow follow-up

- Publish `zinet`, then raise the minimum version where it is required.
- Archive the change.
