# Spec Delta

## ADDED Requirements

### Requirement: Test evidence is shown in the review tab
The Console SHALL show a change's `evidence.md` in its `review` tab under the heading "Test evidence", below `review.md` when there is one, and SHALL show the tab when either exists. It SHALL offer no Approve or Request change for the evidence.

#### Scenario: Evidence without a review [roadmap-page.1]
- **WHEN** a change has `evidence.md` and no `review.md`
- **THEN** there is a `review` tab showing the evidence, with no Approve button
- **TEST** `tests/test_test_evidence.py: test_evidence_alone_gets_a_review_tab_without_approval`

#### Scenario: Review and evidence [roadmap-page.2]
- **WHEN** a change has both
- **THEN** the tab shows the review with its actions, then the evidence
- **TEST** `tests/test_test_evidence.py: test_a_review_comes_before_the_evidence`

#### Scenario: Neither [roadmap-page.3]
- **WHEN** a change has neither
- **THEN** there is no `review` tab
- **TEST** `tests/test_test_evidence.py: test_without_either_there_is_no_review_tab`

### Requirement: The report can be run from the Changes view
In the Changes view with a change shown, the sidebar SHALL offer a "Run test evidence" button above "Snapshot name". Pressing it SHALL run the report for the selected repo and that change and then show the new evidence. No other view SHALL offer it.

#### Scenario: Pressed on a change [roadmap-page.4]
- **WHEN** the user presses the button
- **THEN** the report runs for that change and its `review` tab shows the result, or the page says why it could not
- **TEST** `tests/test_test_evidence.py: test_the_button_runs_the_report_and_shows_it`

#### Scenario: Other views [roadmap-page.5]
- **WHEN** the Milestones, Specs or Decisions view is shown, or no created change is selected
- **THEN** there is no such button
- **TEST** `tests/test_test_evidence.py: test_other_views_have_no_button`
- **TEST** `tests/test_test_evidence.py: test_without_a_created_change_there_is_no_button`
