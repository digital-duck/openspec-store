# Test evidence: add-evidence-report

Repo `openspec-store`, 2026-12-29, code at commit 93b5d99, with uncommitted changes.

Links only: no test was run, and a citation does not prove that a test checks its scenario. Sample them.

16 scenarios: 16 covered, 0 manual, 0 gaps.

| ID | Scenario | Result | Evidence and problems |
|---|---|---|---|
| test-evidence.1 | test-evidence / New scenario without an ID | covered | `tests/test_evidence.py: test_a_new_scenario_without_an_id_is_a_gap` |
| test-evidence.2 | test-evidence / Older scenario without an ID | covered | `tests/test_evidence.py: test_an_older_scenario_without_an_id_is_left_alone` |
| test-evidence.3 | test-evidence / The same ID twice | covered | `tests/test_evidence.py: test_an_id_given_twice_names_both` |
| test-evidence.4 | test-evidence / Both sides agree | covered | `tests/test_evidence.py: test_both_sides_agreeing_is_covered` |
| test-evidence.5 | test-evidence / No citation | covered | `tests/test_evidence.py: test_a_scenario_nothing_cites_is_a_gap` |
| test-evidence.6 | test-evidence / Only one side | covered | `tests/test_evidence.py: test_one_side_only_names_what_is_missing` |
| test-evidence.7 | test-evidence / Cited test is gone | covered | `tests/test_evidence.py: test_a_cited_test_that_is_gone_is_not_found` |
| test-evidence.8 | test-evidence / Checked by a person | covered | `tests/test_evidence.py: test_a_check_by_a_person_is_manual` |
| test-evidence.9 | test-evidence / Citation outside the tests | covered | `tests/test_evidence.py: test_a_file_outside_the_tests_is_not_read` |
| test-evidence.10 | test-evidence / Unknown ID in a test | covered | `tests/test_evidence.py: test_an_id_no_spec_has_is_listed` |
| test-evidence.11 | test-evidence / A change with gaps | covered | `tests/test_evidence.py: test_a_change_with_gaps_is_written_and_succeeds` |
| test-evidence.12 | test-evidence / All main specs | covered | `tests/test_evidence.py: test_all_main_specs_find_a_renamed_test_and_write_nothing` |
| test-evidence.13 | test-evidence / Cannot run | covered | `tests/test_evidence.py: test_what_cannot_be_run_says_why` |
| test-evidence.14 | test-evidence / Linked after archiving | covered | `tests/test_evidence.py: test_an_archived_scenario_linked_later_is_covered` |
| test-evidence.15 | test-evidence / Never linked | covered | `tests/test_evidence.py: test_an_archived_scenario_never_linked_has_no_id` |
| test-evidence.16 | test-evidence / No longer in the specs | covered | `tests/test_evidence.py: test_an_archived_scenario_since_removed_is_said_to_be_gone` |
