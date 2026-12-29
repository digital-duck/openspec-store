# Test evidence: test-evidence-audit

Repo `ui`, 2026-12-29, code at commit efbac30, with uncommitted changes.

Links only: no test was run, and a citation does not prove that a test checks its scenario. Sample them.

15 scenarios: 15 covered, 0 manual, 0 gaps.

| ID | Scenario | Result | Evidence and problems |
|---|---|---|---|
| app-settings.1 | app-settings / Turned on for a repo | covered | `tests/test_test_evidence.py: test_a_picked_repo_is_shown_as_audited` |
| app-settings.2 | app-settings / Not a repo name | covered | `tests/test_test_evidence.py: test_what_is_not_a_list_of_repo_names_is_refused` |
| app-settings.3 | app-settings / Nothing chosen | covered | `tests/test_test_evidence.py: test_no_repo_is_audited_until_chosen` |
| app-settings.4 | app-settings / Audited repo | covered | `tests/test_test_evidence.py: test_a_turn_of_an_audited_repo_asks_for_evidence` |
| app-settings.5 | app-settings / Other repo | covered | `tests/test_test_evidence.py: test_a_turn_of_another_repo_does_not` |
| roadmap-api.1 | roadmap-api / Evidence is there | covered | `tests/test_test_evidence.py: test_the_evidence_of_an_open_or_archived_change_is_returned_without_approval` |
| roadmap-api.2 | roadmap-api / No evidence | covered | `tests/test_test_evidence.py: test_a_change_without_evidence_has_none` |
| roadmap-api.3 | roadmap-api / Report is run | covered | `tests/test_test_evidence.py: test_the_report_is_run_for_the_repo_and_change` |
| roadmap-api.4 | roadmap-api / Unknown repo or change | covered | `tests/test_test_evidence.py: test_an_unknown_repo_or_change_runs_nothing` |
| roadmap-api.5 | roadmap-api / The tool cannot report | covered | `tests/test_test_evidence.py: test_the_tools_reason_is_returned` |
| roadmap-page.1 | roadmap-page / Evidence without a review | covered | `tests/test_test_evidence.py: test_evidence_alone_gets_a_review_tab_without_approval` |
| roadmap-page.2 | roadmap-page / Review and evidence | covered | `tests/test_test_evidence.py: test_a_review_comes_before_the_evidence` |
| roadmap-page.3 | roadmap-page / Neither | covered | `tests/test_test_evidence.py: test_without_either_there_is_no_review_tab` |
| roadmap-page.4 | roadmap-page / Pressed on a change | covered | `tests/test_test_evidence.py: test_the_button_runs_the_report_and_shows_it` |
| roadmap-page.5 | roadmap-page / Other views | covered | `tests/test_test_evidence.py: test_other_views_have_no_button`; `tests/test_test_evidence.py: test_without_a_created_change_there_is_no_button` |
