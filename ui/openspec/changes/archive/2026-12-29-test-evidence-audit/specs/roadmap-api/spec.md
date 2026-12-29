# Spec Delta

## ADDED Requirements

### Requirement: The test evidence of a change can be read
With a change's documents the engine SHALL return the text of `evidence.md` in the change's folder, open or archived, when there is one. It SHALL be returned apart from the documents that can be approved, and reading it SHALL write nothing.

#### Scenario: Evidence is there [roadmap-api.1]
- **WHEN** an open or archived change has `evidence.md`
- **THEN** its text is returned, and it carries no approval
- **TEST** `tests/test_test_evidence.py: test_the_evidence_of_an_open_or_archived_change_is_returned_without_approval`

#### Scenario: No evidence [roadmap-api.2]
- **WHEN** a change has no `evidence.md`
- **THEN** none is returned and there is no error
- **TEST** `tests/test_test_evidence.py: test_a_change_without_evidence_has_none`

### Requirement: The engine can run the evidence report
On request for a registered repo and one of its changes, open or archived, the engine SHALL run the store tool's `evidence` command, so that the change's `evidence.md` is written. It SHALL run it whether or not the repo is audited, on the change's worktree when it has one, and SHALL return the tool's reason when it fails.

#### Scenario: Report is run [roadmap-api.3]
- **WHEN** the report is requested for a change
- **THEN** the store tool is run for that repo and change, and the evidence can be read
- **TEST** `tests/test_test_evidence.py: test_the_report_is_run_for_the_repo_and_change`

#### Scenario: Unknown repo or change [roadmap-api.4]
- **WHEN** the request names a repo or change that does not exist, or a name of the wrong form
- **THEN** it is refused and no command is run
- **TEST** `tests/test_test_evidence.py: test_an_unknown_repo_or_change_runs_nothing`

#### Scenario: The tool cannot report [roadmap-api.5]
- **WHEN** the command fails or the installed tool has no `evidence`
- **THEN** the reason is returned and no file is changed by the engine
- **TEST** `tests/test_test_evidence.py: test_the_tools_reason_is_returned`
