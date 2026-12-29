# test-evidence Specification

## Purpose

Links each spec scenario to the tests that cover it, so the developer can sample-check the evidence and see at once what has none.

## Requirements

### Requirement: Scenarios are identified
For the report, every scenario a change adds SHALL end its heading with an ID of the form `[<capability>.<number>]`. An ID SHALL NOT be given to two scenarios, and a scenario keeps its ID when it is changed.

#### Scenario: New scenario without an ID [test-evidence.1]
- **WHEN** a change adds a scenario without an ID and the report is run
- **THEN** the report lists it as having no ID
- **TEST** `tests/test_evidence.py: test_a_new_scenario_without_an_id_is_a_gap`

#### Scenario: Older scenario without an ID [test-evidence.2]
- **WHEN** a change modifies a requirement whose existing scenarios have no ID
- **THEN** those scenarios are not listed as gaps
- **TEST** `tests/test_evidence.py: test_an_older_scenario_without_an_id_is_left_alone`

#### Scenario: The same ID twice [test-evidence.3]
- **WHEN** two scenarios carry the same ID
- **THEN** the report names the ID and both scenarios
- **TEST** `tests/test_evidence.py: test_an_id_given_twice_names_both`

### Requirement: Scenarios and tests cite each other
A covered scenario SHALL have a `TEST` line for each test that covers it, naming the file and test, and each of those tests SHALL name the scenario's ID in a `Covers:` line of its docstring. A check a person makes SHALL be cited as `manual:` with its place in `verify.md`.

#### Scenario: Both sides agree [test-evidence.4]
- **WHEN** a scenario cites a test and that test's docstring names its ID
- **THEN** the report lists the scenario as covered, with the file and test name
- **TEST** `tests/test_evidence.py: test_both_sides_agreeing_is_covered`

#### Scenario: No citation [test-evidence.5]
- **WHEN** a scenario with an ID has no `TEST` line and no test names it
- **THEN** the report lists it as a gap
- **TEST** `tests/test_evidence.py: test_a_scenario_nothing_cites_is_a_gap`

#### Scenario: Only one side [test-evidence.6]
- **WHEN** a `TEST` line names a test whose docstring lacks the ID, or a test names an ID whose scenario does not cite it
- **THEN** the report names the scenario, the test and the side that is missing
- **TEST** `tests/test_evidence.py: test_one_side_only_names_what_is_missing`

#### Scenario: Cited test is gone [test-evidence.7]
- **WHEN** a `TEST` line names a test that no longer exists
- **THEN** the report lists it as not found
- **TEST** `tests/test_evidence.py: test_a_cited_test_that_is_gone_is_not_found`

#### Scenario: Checked by a person [test-evidence.8]
- **WHEN** a scenario cites `manual: verify.md check 3`
- **THEN** the report lists it as manual, not as covered by a test
- **TEST** `tests/test_evidence.py: test_a_check_by_a_person_is_manual`

#### Scenario: Citation outside the tests [test-evidence.9]
- **WHEN** a `TEST` line names a file outside the code repo's `tests/`
- **THEN** that file is not read and the citation is listed as not found
- **TEST** `tests/test_evidence.py: test_a_file_outside_the_tests_is_not_read`

#### Scenario: Unknown ID in a test [test-evidence.10]
- **WHEN** a test names an ID that no spec or open change has
- **THEN** the report names the test and the ID
- **TEST** `tests/test_evidence.py: test_an_id_no_spec_has_is_listed`

### Requirement: The report lists gaps without blocking
`openspec-store evidence --repo <repo>` SHALL report for one change (`--change`) or all main specs (`--all`) each identified scenario with its citations and problems, and counts of covered, manual and gaps. It SHALL NOT run tests, and gaps SHALL NOT make it fail.

#### Scenario: A change with gaps [test-evidence.11]
- **WHEN** the report is run for a change with an uncovered scenario
- **THEN** it writes `evidence.md` in the change's folder naming the gap, and exits successfully
- **TEST** `tests/test_evidence.py: test_a_change_with_gaps_is_written_and_succeeds`

#### Scenario: All main specs [test-evidence.12]
- **WHEN** a test cited by an archived scenario is renamed and the report is run with `--all`
- **THEN** the old citation is listed as not found
- **TEST** `tests/test_evidence.py: test_all_main_specs_find_a_renamed_test_and_write_nothing`

#### Scenario: Cannot run [test-evidence.13]
- **WHEN** the repo or change cannot be found
- **THEN** it says why and exits with an error
- **TEST** `tests/test_evidence.py: test_what_cannot_be_run_says_why`

### Requirement: An archived change can be audited
For an archived change the report SHALL list every scenario of its delta specs as the main specs and tests are now, say the date and commit it looked at, and save `evidence.md` in the archived folder. It SHALL NOT change the archived specs.

#### Scenario: Linked after archiving [test-evidence.14]
- **WHEN** an archived scenario was given an ID and citations in the main spec later
- **THEN** the report lists it as covered
- **TEST** `tests/test_evidence.py: test_an_archived_scenario_linked_later_is_covered`

#### Scenario: Never linked [test-evidence.15]
- **WHEN** a scenario of an archived change has no ID
- **THEN** the report lists it as having no ID
- **TEST** `tests/test_evidence.py: test_an_archived_scenario_never_linked_has_no_id`

#### Scenario: No longer in the specs [test-evidence.16]
- **WHEN** a later change removed or renamed a scenario of the archived change
- **THEN** the report says it is no longer in the main specs
- **TEST** `tests/test_evidence.py: test_an_archived_scenario_since_removed_is_said_to_be_gone`
