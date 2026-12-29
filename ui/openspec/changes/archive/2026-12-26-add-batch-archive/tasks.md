# Tasks

## 1. Engine: the queue takes an action

- [x] 1.1 Add `action` to the queue and to `queue_view` (`action`, and `position`/`total` over items not marked `excluded`). Verify with a test that a three-item queue with one excluded item reports `total` 2.
- [x] 1.2 Add `ChatService.batch(repo, action, changes, change)` (keeping `apply_many` as a wrapper): read the roadmap states, mark ticked changes of the other state as skipped and excluded with a reason, refuse unknown names or no match, order the matching ones with `ordered`, and pass the OpenSpec root as `archiving` for Archive. Verify in `tests/test_batch.py` that archive runs complete changes in list order and that unknown or no-match requests are refused with nothing logged.
- [x] 1.3 Make `_run_queue` send the prompt for its action, run the "Start after" check only for apply, and skip items already skipped. Verify that the archive prompts are `/openspec-archive-change <name> (store ...)`, that the prerequisite check is not run for archive, and that apply still behaves as before (existing batch tests pass).
- [x] 1.4 Cover Archive's queue rules in `tests/test_batch.py`: a failed turn ends the queue, Stop ends the rest, a running archive refuses the queue, a mixed list skips the other kind, and one match among several ticked is a queue of one. Verify with `pytest tests/test_batch.py`.

## 2. API and client

- [x] 2.1 Add `action` (`apply` | `archive`, default `apply`) to `BatchIn`, pass it to `ChatService.batch`, and add `action` to `ApiClient.chat_batch`. Verify with a test that an unknown action is refused and that a body without `action` still applies.
- [x] 2.2 Update `tests/test_change_conversations.py` and `tests/test_ui_console.py` client tests for the new queue fields. Verify with `pytest tests/test_change_conversations.py tests/test_ui_client.py`.

## 3. Console page

- [x] 3.1 Give ready-to-archive changes a checkbox labelled "Archive <name> together with the other ticked changes", keep "Apply ..." for in-progress ones, and pass the ticked changes with their states, in list order, to the chat panel. Verify in `tests/test_ui_console.py` that exactly the in-progress and ready-to-archive changes have a checkbox and that planned and archived ones have none.
- [x] 3.2 Make Apply and Archive start a batch when two or more are ticked: enabled only if a ticked change matches, hover text naming what runs and what is skipped, click sends all ticked names with the action, and never falls back to the selected change. Verify that a mixed selection starts the right queue, that one match among two ticked is a queue of one, and that no match disables the button.
- [x] 3.3 Show the action in the queue text ("Archiving 2 of 3", "Archive of N changes ended.") and the skipped reasons for excluded changes. Verify with a UI test that follows an Archive queue to its end.

## 4. Documentation and check

- [x] 4.1 Describe batch Archive and the mixed-selection rule in the README next to "Apply on several changes" and verify the text against the behaviour the new UI tests pin down.
- [x] 4.2 Run the whole suite and check `openspec validate add-batch-archive --strict --store ui`. Verify both pass (the long-requirement warning of the modified block is expected).

## Workflow follow-up

- Archive the change after review, and commit the store before the code repo.
