# Spec Delta

## ADDED Requirements

### Requirement: Checkouts can be added without a restart
The engine SHALL also read the checkouts kept in the settings file, after those of `OPENSPEC_UI_STORE_DIR`, from the next request on. With the variable unset, the command's own checkout SHALL stay in use beside them when it has one.

#### Scenario: Added while running
- **WHEN** a checkout is added on the Settings page
- **THEN** its repos are listed without restarting the engine

#### Scenario: Beside the environment's
- **WHEN** the variable names one checkout and the settings file another
- **THEN** both are read, the variable's first

#### Scenario: Variable unset
- **WHEN** the variable is unset, the command has its own checkout and one was added on the page
- **THEN** repos of both are listed with their code folders

#### Scenario: Added checkout is gone
- **WHEN** a checkout in the settings file is not a folder
- **THEN** listing repos is refused with a message that names the settings file and that entry
