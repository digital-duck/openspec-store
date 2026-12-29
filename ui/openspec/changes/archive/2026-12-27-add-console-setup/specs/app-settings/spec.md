# Spec Delta

## ADDED Requirements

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

## MODIFIED Requirements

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
