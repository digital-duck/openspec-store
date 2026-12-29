# roadmap-api Specification

## Purpose

Lets any client see and refresh the roadmap of a chosen repo through the engine.

## Requirements

### Requirement: Engine lists selectable repos
The engine SHALL list the registered OpenSpec stores, each with its code folder when known, and SHALL refuse any repo that is not one of them.

#### Scenario: List repos
- **WHEN** a client asks for the repo list
- **THEN** it receives the registered stores

#### Scenario: Unknown location
- **WHEN** a store has no recorded code folder
- **THEN** it is listed without one

#### Scenario: A path or unknown name
- **WHEN** a client names a repo that is not a registered store
- **THEN** the request is refused and nothing is read or written

### Requirement: Reading a roadmap never writes
The engine SHALL return a repo's existing roadmap with its modification time, or state that none has been generated, without creating or changing files.

#### Scenario: Not yet generated
- **WHEN** a client reads a repo with no roadmap file
- **THEN** the response says it is not generated and no file is created

### Requirement: Documents of a change or spec can be read
The engine SHALL list every change in a roadmap, and return the markdown documents recorded for one change or spec, reading only `.md` files inside the repo's `openspec/` folder and writing nothing.

#### Scenario: Change documents
- **WHEN** a client asks for a change's documents
- **THEN** it receives each of its recorded documents with its text

#### Scenario: Draft spec
- **WHEN** a client asks for a spec that has no published file
- **THEN** it receives the delta specs that define it

#### Scenario: Document moved since the last refresh
- **WHEN** a recorded file no longer exists
- **THEN** the response marks that document as missing

### Requirement: A named snapshot can be saved
On request with a name, the engine SHALL save a snapshot of the current roadmap and return the saved file and the refreshed roadmap.

#### Scenario: Snapshot
- **WHEN** a client requests a snapshot named `mvp-1`
- **THEN** a dated snapshot is saved and its location is returned

#### Scenario: Refused name
- **WHEN** the name is invalid or a snapshot with it already exists today
- **THEN** the client receives the reason and existing snapshots are unchanged

### Requirement: Refresh generates or regenerates the roadmap
On request the engine SHALL generate the roadmap, replacing any existing one, and return the new content.

#### Scenario: Refresh
- **WHEN** a client refreshes a repo, with or without an existing file
- **THEN** the file reflects the current artifacts and is returned

#### Scenario: Generation fails
- **WHEN** the repo is invalid, the plan file is invalid, or the roadmap tool is unavailable
- **THEN** the client receives an error with the reason and any earlier roadmap is unchanged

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

### Requirement: Messages name the configured command
Every message of the engine that tells the developer to run the store command, or that it was not found or is too old, SHALL name the command that is configured, as its file name without the folder, and SHALL say which setting chooses it.

#### Scenario: No code folder
- **WHEN** a repo has no recorded code folder and the command is `/opt/bin/openspec-store`
- **THEN** the message says to run `openspec-store register <folder>`

#### Scenario: Command missing
- **WHEN** the configured command cannot be run
- **THEN** the message names it and says `OPENSPEC_UI_STORE_COMMAND` chooses it

### Requirement: The engine reports the store tool in force
The engine SHALL report the configured command, its file name and every configured checkout without running the command, so a client can ask on every page view. No checkout set SHALL be reported as an empty list.

#### Scenario: Ask
- **WHEN** a client asks which store tool is in force
- **THEN** it receives the command, its name and the checkouts in the order configured, or none, and no process is started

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
