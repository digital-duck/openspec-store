## MODIFIED Requirements

### Requirement: The store command and checkout are configurable
The engine SHALL run the repo store command named by `OPENSPEC_UI_STORE_COMMAND`, else the older `OPENSPEC_UI_GRAPH_STORE`, else `openspec-store`; the new name wins when both are set, and a blank value counts as unset. `OPENSPEC_UI_STORE_DIR` SHALL name one checkout of repo stores or several, separated by the operating system's path separator, and the engine SHALL pass each to the command when listing repos. Unset or blank, it passes none.

#### Scenario: Nothing set
- **WHEN** neither command variable is set
- **THEN** the engine runs `openspec-store` and passes no checkout

#### Scenario: Command chosen
- **WHEN** `OPENSPEC_UI_STORE_COMMAND` is `graph-store`
- **THEN** every repo listing and roadmap request runs `graph-store`

#### Scenario: Old variable only
- **WHEN** only `OPENSPEC_UI_GRAPH_STORE` is set
- **THEN** that command is used

#### Scenario: Both variables
- **WHEN** `OPENSPEC_UI_STORE_COMMAND` and `OPENSPEC_UI_GRAPH_STORE` are both set
- **THEN** the value of `OPENSPEC_UI_STORE_COMMAND` is used

#### Scenario: Checkout set
- **WHEN** `OPENSPEC_UI_STORE_DIR` names one folder
- **THEN** repos are listed from that checkout with one call to the command

#### Scenario: Several checkouts
- **WHEN** `OPENSPEC_UI_STORE_DIR` names two folders separated by the path separator
- **THEN** the command is run once for each, in the order given

#### Scenario: Checkout is not a folder
- **WHEN** any entry of `OPENSPEC_UI_STORE_DIR` is not a folder
- **THEN** listing repos is refused with a message that names `OPENSPEC_UI_STORE_DIR` and that entry, and nothing is read or written

#### Scenario: A checkout named twice
- **WHEN** the same folder appears twice, in any spelling that resolves to it
- **THEN** it is used once

## ADDED Requirements

### Requirement: The default command is found where the Console was installed
With no command configured, the engine SHALL use `openspec-store` from `PATH`, and when `PATH` has none, the one installed beside the Python interpreter that runs the engine. A command named by a variable SHALL be used as written.

#### Scenario: On the path
- **WHEN** `openspec-store` is on `PATH`
- **THEN** it is the command used

#### Scenario: Beside the interpreter only
- **WHEN** `PATH` has no `openspec-store` but the interpreter's folder has one
- **THEN** that one is used

#### Scenario: Nowhere
- **WHEN** neither has it
- **THEN** repo requests fail with a message that says `openspec-store` is a dependency of the Console and how to reinstall it

#### Scenario: Named explicitly
- **WHEN** `OPENSPEC_UI_STORE_COMMAND` names a command or a path
- **THEN** it is used as written, with no search

### Requirement: The store tool is a declared dependency
The Console's package SHALL declare `openspec-store` among its dependencies, so that installing the Console installs the command it runs by default.

#### Scenario: Declared
- **WHEN** the package metadata is read
- **THEN** `openspec-store` is one of the dependencies

#### Scenario: Fresh install
- **WHEN** the Console is installed into an empty environment
- **THEN** `openspec-store` is installed beside `openspec-ui`
