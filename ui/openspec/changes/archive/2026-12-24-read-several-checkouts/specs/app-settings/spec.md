## MODIFIED Requirements

### Requirement: The Settings page shows the repo store tool
The Settings page SHALL show, read-only, the store command in force, its version and every checkout it reads, or that the command finds its own. It SHALL NOT offer to change them, and SHALL say they are set in the engine's environment.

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
- **WHEN** the user looks for a way to change the command or the checkouts
- **THEN** the page offers none and names the environment variables that set them
