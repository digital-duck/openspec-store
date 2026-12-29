# Tasks

Needs change `add-evidence-report` of the `openspec-store` store first. Each test written here names the scenarios it covers, and each covered scenario cites it back.

## 1. The switch

- [x] 1.1 `test_evidence` in `app_settings.py` and `PUT /settings`; verify with tests for app-settings.2 and .3
- [x] 1.2 The choice on the Settings page; verify with a page test for app-settings.1
- [x] 1.3 Add the request to the turns of audited repos, require the new `openspec-store`, and describe both in `docs/DEV/console-design.md` section 14; verify with tests for app-settings.4 and .5

- [x] 1.4 Return `evidence.md` with a change's documents; verify with tests for roadmap-api.1 and .2, for an open and an archived change
- [x] 1.5 Show it in the `review` tab and describe it in `docs/DEV/console-design.md` section 14; verify with page tests for roadmap-page.1 to .3
- [x] 1.6 `POST /evidence` and the client method, running the store command; verify with tests for roadmap-api.3 to .5, with a stub `evidence` command
- [x] 1.7 The "Run test evidence" button above "Snapshot name" in the Changes view; verify with page tests for roadmap-page.4 and .5

## 2. Backfill add-dashboard-page

- [x] 2.1 Give the `change-board` scenarios IDs and link them with `tests/test_board.py` and `tests/test_ui_board.py`; verify `openspec validate --specs --strict` and `pytest` pass
- [x] 2.2 Complete the tests of the weak rows named in design.md, or leave each as a gap with the reason; verify with `pytest`
- [x] 2.3 Run the report for `add-dashboard-page`; verify its `evidence.md` lists all 34 scenarios and every gap

## 3. Check

- [x] 3.1 Link this change's own scenarios and run the report; verify 15 scenarios with no gap, or name each
- [x] 3.2 **(owner)** Open `add-dashboard-page` in the Console, read its evidence in the `review` tab, sample three citations and say whether this is enough to review by

## Workflow follow-up

- Archive, then run `openspec-store evidence --repo ui --all`.
