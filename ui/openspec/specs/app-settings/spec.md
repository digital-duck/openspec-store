# app-settings Specification

## Purpose

Lets the developer see and choose how the app runs the coding agent, without editing environment variables.

## Requirements

### Requirement: The developer chooses how the agent runs
The system SHALL offer a Settings page to choose the runner (`claude -p` or the Agent SDK), the model and the effort level, each also able to be left at its default. A choice SHALL be kept across restarts, SHALL apply to all repos from the next turn without restarting the engine, and SHALL NOT change a turn that is running.

#### Scenario: Choose a model
- **WHEN** the user picks a model and sends a message
- **THEN** the turn uses that model

#### Scenario: Default
- **WHEN** nothing has been chosen
- **THEN** the app behaves as its environment and Claude Code's own settings say

#### Scenario: Selected runner not available
- **WHEN** the user picks the Agent SDK and it is not installed
- **THEN** the page says what to install and the choice is not saved

### Requirement: The developer sets how many turns run at once
The Settings page SHALL let the user set the limit on running turns, from 1 to 10, or leave it at its default. It SHALL apply from the next message and SHALL NOT stop a turn that is running.

#### Scenario: Raise the limit
- **WHEN** the limit was reached and the user raises it
- **THEN** the next message starts a turn

#### Scenario: Lower it below what is running
- **WHEN** more turns are running than the new limit
- **THEN** they go on, and no further turn starts until fewer than the limit run

#### Scenario: Out of range
- **WHEN** a request sets the limit below 1 or above 10
- **THEN** it is refused and nothing changes

### Requirement: What is in force is visible
For each setting the page SHALL show the value the next turn will use as far as the system knows it, and where it comes from: the user's choice, the engine's environment, or the default. It SHALL show the Claude Code sign-in state.

#### Scenario: Model set by the environment
- **WHEN** no model is chosen and the engine's environment names one
- **THEN** the page shows that name and says it comes from the environment

### Requirement: Installed agents are shown
The page SHALL show which known coding agents are installed, with their versions, and SHALL allow selecting only those the system can run with permission requests reaching the user.

#### Scenario: An agent without support
- **WHEN** another agent is installed
- **THEN** it is shown as not supported yet and cannot be selected

### Requirement: Settings cannot widen what the agent may do
The page and its routes SHALL accept only values from the lists and ranges the engine offers, SHALL NOT accept program paths, addresses or keys, except the folders and git URLs of `console-setup`, and SHALL NOT affect permission requests. Models beyond the built-in names SHALL be added only by editing the settings file.

#### Scenario: A value that is not offered
- **WHEN** a request sets a value the engine does not offer
- **THEN** it is refused and nothing changes

#### Scenario: Unreadable settings file
- **WHEN** the settings file cannot be read as settings
- **THEN** the reason is shown, the file is not overwritten and no turn starts until it is fixed

#### Scenario: A folder outside setup
- **WHEN** a request to change the settings carries a checkout, folder or URL
- **THEN** no checkout is added or changed by it

### Requirement: The Settings page shows the repo store tool
The Settings page SHALL show the store command in force, its version and every checkout it reads, or that the command finds its own. It SHALL NOT offer to change the command or the checkouts of the engine's environment, and SHALL say that is where they are set. Checkouts added on the page SHALL be shown as such.

#### Scenario: Shown
- **WHEN** the user opens the Settings page
- **THEN** it shows the command, its version and each checkout in force

#### Scenario: Several checkouts
- **WHEN** two checkouts are configured
- **THEN** both are shown, in the order configured

#### Scenario: No checkout set
- **WHEN** `OPENSPEC_UI_STORE_DIR` is not set
- **THEN** the checkout reads "the command's own"

#### Scenario: Version not available
- **WHEN** the command cannot report a version
- **THEN** the page shows a dash and the rest is still shown

#### Scenario: Not editable
- **WHEN** the user looks for a way to change the command or a checkout set in the environment
- **THEN** the page offers none and names the environment variables that set them

#### Scenario: Added on the page
- **WHEN** a store was set up on the page
- **THEN** its checkout is shown after those of the environment, as added on the page

### Requirement: The Settings page has sections
The Settings page SHALL link three sections in the sidebar and show one at a time: what is in force, the agent, and stores with repos. The address SHALL name the section, so that it can be bookmarked, and an action SHALL leave the user in the section it was made in.

#### Scenario: Opened from the menu
- **WHEN** the user opens the page for the first time
- **THEN** it shows what is in force: the values for the next turn, the sign-in state, and the store command with its checkouts

#### Scenario: Another section
- **WHEN** the user picks the agent section
- **THEN** only the choices for the agent and the known coding agents with their providers are shown, and its link is marked

#### Scenario: Unknown section
- **WHEN** the address names a section that does not exist
- **THEN** what is in force is shown

#### Scenario: Sent there to set up
- **WHEN** a page without repos links to the setup
- **THEN** the link opens the section for stores and repos

#### Scenario: Saved
- **WHEN** the user saves a choice for the agent
- **THEN** the agent section stays open and says it was saved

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
