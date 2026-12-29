# Spec Delta

## ADDED Requirements

### Requirement: The developer chooses the repos audited for test evidence
The Settings page SHALL let the developer choose, from the registered repos, those where the test evidence audit is on. The choice SHALL be kept in the settings file, no repo SHALL be audited until chosen, and a choice SHALL apply from the next turn without a restart.

#### Scenario: Turned on for a repo [app-settings.1]
- **WHEN** the developer picks `ui` and saves
- **THEN** the page shows `ui` as audited
- **TEST** `tests/test_test_evidence.py: test_a_picked_repo_is_shown_as_audited`

#### Scenario: Not a repo name [app-settings.2]
- **WHEN** a value that is not a list of repo names is sent or found in the settings file
- **THEN** it is refused with the reason and the file is left as it was
- **TEST** `tests/test_test_evidence.py: test_what_is_not_a_list_of_repo_names_is_refused`

#### Scenario: Nothing chosen [app-settings.3]
- **WHEN** the settings file holds no choice
- **THEN** no repo is audited
- **TEST** `tests/test_test_evidence.py: test_no_repo_is_audited_until_chosen`

### Requirement: Turns in an audited repo ask for test evidence
The engine SHALL tell the agent in each turn of an audited repo to give new scenarios IDs, link them with their tests, run the evidence report and say which gaps remain. A turn of another repo SHALL carry no such text.

#### Scenario: Audited repo [app-settings.4]
- **WHEN** a turn starts in an audited repo
- **THEN** what is sent to the agent includes the request for test evidence
- **TEST** `tests/test_test_evidence.py: test_a_turn_of_an_audited_repo_asks_for_evidence`

#### Scenario: Other repo [app-settings.5]
- **WHEN** a turn starts in a repo that is not audited
- **THEN** what is sent to the agent does not include it
- **TEST** `tests/test_test_evidence.py: test_a_turn_of_another_repo_does_not`
