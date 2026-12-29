## MODIFIED Requirements

### Requirement: The store command and checkout are configurable
The engine SHALL run the repo store command named by `OPENSPEC_UI_STORE_COMMAND`, else the older `OPENSPEC_UI_GRAPH_STORE`, else `graph-store`; the new name wins when both are set, and a blank value counts as unset. `OPENSPEC_UI_STORE_DIR` SHALL name one checkout of repo stores or several, separated by the operating system's path separator, and the engine SHALL pass each to the command when listing repos. Unset or blank, it passes none.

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
- **WHEN** `OPENSPEC_UI_STORE_DIR` names one folder
- **THEN** repos are listed from that checkout with one call to the command, as before

#### Scenario: Several checkouts
- **WHEN** `OPENSPEC_UI_STORE_DIR` names two folders separated by the path separator
- **THEN** the command is run once for each, in the order given

#### Scenario: Checkout is not a folder
- **WHEN** any entry of `OPENSPEC_UI_STORE_DIR` is not a folder
- **THEN** listing repos is refused with a message that names `OPENSPEC_UI_STORE_DIR` and that entry, and nothing is read or written

#### Scenario: A checkout named twice
- **WHEN** the same folder appears twice, in any spelling that resolves to it
- **THEN** it is used once

### Requirement: The engine reports the store tool in force
The engine SHALL report the configured command, its file name and every configured checkout without running the command, so a client can ask on every page view. No checkout set SHALL be reported as an empty list.

#### Scenario: Ask
- **WHEN** a client asks which store tool is in force
- **THEN** it receives the command, its name and the checkouts in the order configured, or none, and no process is started

## ADDED Requirements

### Requirement: Repos of several checkouts are listed together
When several checkouts are configured, the engine SHALL list each repo once, by repo id. A repo's code folder SHALL be the one recorded in the checkout that holds its store folder; when that checkout is not configured or records none, it SHALL be the first configured checkout that records one.

#### Scenario: Each repo gets its own checkout's record
- **WHEN** `zinet` is held by checkout B, `ui` by checkout A, and each is recorded only in the checkout that holds it
- **THEN** both are listed with their code folders

#### Scenario: Holder records none
- **WHEN** the checkout that holds a repo's store folder records no code folder for it, and another configured checkout does
- **THEN** that record is used

#### Scenario: Nobody records it
- **WHEN** no configured checkout records a code folder for a repo
- **THEN** it is listed without one

#### Scenario: Held outside the configured checkouts
- **WHEN** a registered store's folder is in a checkout that is not configured
- **THEN** it is still listed, with that checkout as its own, and takes a code folder by the fallback rule

### Requirement: Each listed repo names its checkout
Each listed repo SHALL report the checkout that holds its store folder, as the folder's path and its name (the last part of the path).

#### Scenario: Checkout reported
- **WHEN** a client asks for the repo list
- **THEN** every repo carries the path of its checkout and the name of that folder

#### Scenario: Checkout set
- **WHEN** only one checkout is configured
- **THEN** repos still carry their checkout, so a client can tell it is the only one
