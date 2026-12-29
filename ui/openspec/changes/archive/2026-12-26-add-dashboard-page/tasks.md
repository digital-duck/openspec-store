# Tasks

## 1. Fresh roadmap files

- [x] 1.1 `roadmap.py`: a repo's fingerprint, and `refresh_stale()` that refreshes only repos whose fingerprint changed, four at a time, and returns the reason for each that failed. Verify: `pytest tests/test_board.py` with the stub's `calls.log`: a ticked task, a deleted and an archived change each cause one refresh; no change causes none; a missing file is generated.
- [x] 1.2 A failed refresh is not run again until a file changes, and `refresh`/`snapshot` record the fingerprint. Verify: tests with an invalid `milestones.yaml` (one call over two checks, a new call after an edit) and with a refresh followed by a check (no second call).
- [x] 1.3 `stores()` takes an optional maximum age; the default stays 3 s. Verify: a test counts `locations` calls; `pytest tests/test_roadmap_api.py` passes unchanged.

## 2. The board's data

- [x] 2.1 `board.py`: load the roadmap files, kept by modified time, and give each change its stage; leave out planned ones. Verify: tests for each row of the stage table in `design.md`.
- [x] 2.2 The summary from the proposal's "Why". Verify: tests for markdown marks and links removed, a long text cut at a word, no proposal, no "Why", and a recorded path outside `openspec/` refused without losing the board.
- [x] 2.3 The artifact chain for Planning through `openspec status`, kept until the repo's files change. Verify: tests with a stub `openspec` in `roadmap_stub.py`: new change, skipped specs, command missing, command failing, and one call over two checks.
- [x] 2.4 `ChatService.active()`. Verify: tests with the fake agent for a running turn, a waiting one, one with no change selected, an ended one, and a repo with worktrees.
- [x] 2.5 `POST /board/refresh` and the client's `board()` with its 60 s limit. Verify: an API test of the whole answer with two repos, one with an invalid plan file: it is named under `problems`, its last cards are shown and the other repo is complete.
- [x] 2.6 Describe the endpoint, when roadmap files are refreshed and what is kept in memory in `docs/DEV/console-design.md` section 14. Verify: read against the code.

## 3. The Console's links

- [x] 3.1 A link to a change that is not listed says so and selects nothing; picking another repo drops the old entry from the address. Verify: tests in `tests/test_ui_console.py` for the three scenarios of the `roadmap-page` delta.

## 4. The page and the menu

- [x] 4.1 `ui/app.py`: OpenSpec (default), Console, Chat Log, Settings; pass an old Console bookmark on; rename the Console's heading. Change the setup of the page tests to open the Console. Verify: tests for the plain address, an old bookmark with `store`, `repo`, `view` and `item`, and the order of the menu; `pytest tests/test_ui_console.py tests/test_ui_chatlog.py tests/test_ui_settings.py tests/test_ui_decisions.py tests/test_ui_worktrees.py` passes.
- [x] 4.2 `ui/board_page.py`: four columns with counts and cards (repo, name, summary, task bar or chain, agent mark), the line for turns with no change, and the note for repos in trouble. Verify: page tests for a card of each stage, both marks, HTML in a proposal shown as text, a repo in trouble, the engine unreachable and an engine without the endpoint.
- [x] 4.3 Repo pills, search, sort and the Archived switch. Verify: page tests for each, for column counts following the filter, for "nothing matches", and for 30 of more than 30 archived.
- [x] 4.4 A card opens its change in the Console, also when the Console showed another repo; the board checks again every 10 s and keeps the choices. Verify: a page test from repo A to a card of repo B, and one where a task is ticked between two runs with a filter set.
- [x] 4.5 Update the Pages section and addresses in `README.md` and the views part of `docs/DEV/console-design.md`. Verify: read against the page.

- [x] 4.6 `ui/board_page.py`: a narrower sort choice and a Store choice (`openspec-store` first and picked at first, other stores, All), shown only with several stores and kept like the other choices. Verify: page tests for the choice, picking a store and All, no `openspec-store` (All is picked), and one store (no choice).
- [x] 4.7 `ui/board_page.py`: a Clear button before Archived, and counts in parentheses in the repo pills and column headings. Verify: a page test that Clear resets search, sort and store and leaves the repo; the count tests read `(n)`.

## 5. Check

- [x] 5.1 Run the whole suite, with its files split over parallel runs. Verify: every test file ran and there are no new failures.
- [x] 5.2 Open the board on the real stores in a browser, in light and dark mode and in a narrow window. Verify: cards match `openspec list` for three repos, names and pills are readable, old bookmark, menu and Back work, and a task ticked by hand in a scratch store shows within 15 seconds.
- [x] 5.3 Developer check by Wen: look and feel against the reference screenshot, and the marks during a real turn. Verify: Wen says it is right.

## Workflow follow-up

- Commit and push the store first, then the code repo.
- Archive with `openspec archive add-dashboard-page --store ui -y` after 5.3.
