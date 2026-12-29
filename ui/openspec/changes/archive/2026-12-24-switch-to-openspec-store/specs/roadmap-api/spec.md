## ADDED Requirements

### Requirement: The store command and checkout are configurable
The engine SHALL run the repo store command named by `OPENSPEC_UI_STORE_COMMAND`, or by the older `OPENSPEC_UI_GRAPH_STORE` when the new one is not set or is blank, or `graph-store` when neither is set. When `OPENSPEC_UI_STORE_DIR` names a checkout, the engine SHALL pass it to the command when listing repos; when it is not set or is blank, the engine SHALL pass none. The new name SHALL win when both are set.

#### Scenario: Nothing set
- **WHEN** neither variable is set
- **THEN** the engine runs `graph-store` and passes no checkout, exactly as before

#### Scenario: Command chosen
- **WHEN** `OPENSPEC_UI_STORE_COMMAND` is `openspec-store`
- **THEN** every repo listing and roadmap request runs `openspec-store`

#### Scenario: Old variable only
- **WHEN** only `OPENSPEC_UI_GRAPH_STORE` is set
- **THEN** that command is used

#### Scenario: Both variables
- **WHEN** `OPENSPEC_UI_STORE_COMMAND` and `OPENSPEC_UI_GRAPH_STORE` are both set
- **THEN** the value of `OPENSPEC_UI_STORE_COMMAND` is used

#### Scenario: Checkout set
- **WHEN** `OPENSPEC_UI_STORE_DIR` names a folder
- **THEN** repos are listed from that checkout, so the code folders recorded there are shown

#### Scenario: Checkout is not a folder
- **WHEN** `OPENSPEC_UI_STORE_DIR` names something that is not a folder
- **THEN** listing repos is refused with a message that names `OPENSPEC_UI_STORE_DIR`, and nothing is read or written

### Requirement: Messages name the configured command
Every message of the engine that tells the developer to run the store command, or that it was not found or is too old, SHALL name the command that is configured, as its file name without the folder, and SHALL say which setting chooses it.

#### Scenario: No code folder
- **WHEN** a repo has no recorded code folder and the command is `/opt/bin/openspec-store`
- **THEN** the message says to run `openspec-store register <folder>`

#### Scenario: Command missing
- **WHEN** the configured command cannot be run
- **THEN** the message names it and says `OPENSPEC_UI_STORE_COMMAND` chooses it

### Requirement: The engine reports the store tool in force
The engine SHALL report the configured command, its file name and the configured checkout without running the command, so a client can ask on every page view. A checkout that is not set SHALL be reported as none.

#### Scenario: Ask
- **WHEN** a client asks which store tool is in force
- **THEN** it receives the command, its name and the checkout or none, and no process is started
