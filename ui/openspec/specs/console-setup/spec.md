# console-setup Specification

## Purpose

Lets a user set up the stores that hold their specs and register code repos from the Console, without the command line.

## Requirements

### Requirement: A store can be created from the Console
The Settings page SHALL offer to create a private store checkout, named `my-store` unless the user names it otherwise. It SHALL be in use without restarting the engine.

#### Scenario: Default name
- **WHEN** a user without a store creates one and keeps the name
- **THEN** `~/openspec/my-store` is created and repos can be registered into it

#### Scenario: Name not usable
- **WHEN** the name has a path separator or starts with a dot or dash
- **THEN** it is refused and nothing is created

### Requirement: An existing store can be connected
The Settings page SHALL let the user connect a checkout they already have, by folder or git URL, and SHALL add it to those in use.

#### Scenario: From GitHub
- **WHEN** the user connects the URL of their store
- **THEN** it is cloned, its stores are registered and its repos are listed

### Requirement: Backup is shown and done on request
For each of the user's stores the page SHALL show whether it is backed up, and what is not. It SHALL push only when the user asks, and SHALL ask again when the repo is public or its visibility is unknown.

#### Scenario: Not backed up
- **WHEN** a store has no remote, uncommitted files or commits not pushed
- **THEN** the page says it is not backed up and lists why

#### Scenario: Private repo
- **WHEN** the user gives the URL of an empty private repo and pushes
- **THEN** the store is pushed and shown as backed up

#### Scenario: Public repo
- **WHEN** the repo is public and the user has not confirmed
- **THEN** nothing is pushed and the page says the repo is public

### Requirement: A repo can be registered from the Console
The Settings page SHALL register a repo, given as a folder or git URL, into a store the user picks. It SHALL show first what would happen, and the engine SHALL refuse a registration whose values were not previewed.

#### Scenario: Folder
- **WHEN** the user previews a folder and confirms
- **THEN** the repo is registered and can be picked in the Console
- **AND** the page names the folders to commit, the store first

#### Scenario: No preview
- **WHEN** a client asks to register values that differ from the latest preview
- **THEN** it is refused and nothing changes

#### Scenario: Turn running
- **WHEN** an agent turn is running in that repo
- **THEN** the registration is refused and nothing changes

#### Scenario: Registered with a problem
- **WHEN** the repo is registered but the final check of its specs fails
- **THEN** the page says it is registered and shows the problem

### Requirement: The author's repos are optional
The page SHALL offer the `openspec-store` examples and the Console's source as extras, with nothing preselected. Examples SHALL be shown only for the stores the user picks, and SHALL NOT be offered as a place to register the user's repos.

#### Scenario: Not taken
- **WHEN** the user sets up a store and ignores the extras
- **THEN** nothing of them is cloned or listed

#### Scenario: One example
- **WHEN** the user gets the examples and picks one store
- **THEN** only that one is listed among the repos

#### Scenario: Not a target
- **WHEN** the user registers a repo
- **THEN** the examples checkout is not among the stores offered, and the engine refuses it

### Requirement: Setup work runs in the background
Setup steps that change something SHALL run one at a time without blocking the page, and SHALL show whether they are running, done or failed, with the command's output.

#### Scenario: Slow clone
- **WHEN** a clone takes longer than a page request may
- **THEN** it goes on, and the page shows the result when it ends

#### Scenario: Second step
- **WHEN** a step is started while another runs
- **THEN** it is refused

#### Scenario: Git wants a password
- **WHEN** git would ask for a password
- **THEN** the step fails with git's message and does not wait

### Requirement: Setup input is limited
The engine SHALL refuse a git URL that carries a password or token or is neither `https` nor SSH, and SHALL NOT treat any value as an option of a command.

#### Scenario: Token in the URL
- **WHEN** a URL with a token is sent
- **THEN** it is refused, and the token is in no message, job or log

#### Scenario: Value that looks like an option
- **WHEN** a folder is given as `--remove`
- **THEN** it is refused

### Requirement: An empty Console points to setup
When no repo can be listed because there is no store, or none is registered, the board and the Console SHALL link to the setup on the Settings page.

#### Scenario: First start
- **WHEN** a new user opens the Console
- **THEN** the page that opens links to the Settings page

### Requirement: A repo can be moved between stores from the Console
The Settings page SHALL let the user move a registered repo from one of their stores to another of their stores. It SHALL show first what the move would check and do, and the engine SHALL refuse a move whose values were not previewed. The move SHALL be the `openspec-store move` command, so its checks apply: when the target is public or not known to be private, the repo must be public and the store's files must pass the audit.

#### Scenario: Move to another store
- **WHEN** the user picks a source store, one of its repos and another store of their own, previews, and confirms
- **THEN** the repo's store folder is in the target, the repo is listed under the target, and the page names the two checkouts to commit and push, the target first

#### Scenario: Preview shows the checks
- **WHEN** the user previews a move
- **THEN** the page shows the command's report (target, visibility, audit, result) and the steps it would take, and changes nothing

#### Scenario: Blocked by a check
- **WHEN** the target is public, the audit finds a personal email in the store, and the force toggle is off
- **THEN** the preview says the move is blocked and lists the finding, and the move button is not offered

#### Scenario: Only own stores
- **WHEN** the user opens the move block
- **THEN** the examples checkout is not offered as a source or a target, and the engine refuses it

#### Scenario: Same store
- **WHEN** the source and the target are the same store
- **THEN** the page does not offer to move, and the engine refuses it

#### Scenario: No preview
- **WHEN** a client asks to move values that differ from the latest preview
- **THEN** it is refused and nothing changes

#### Scenario: Turn running
- **WHEN** an agent turn is running in that repo
- **THEN** the move is refused and nothing changes

#### Scenario: Nothing is pushed
- **WHEN** a move completes
- **THEN** no push ran, and the page says so

### Requirement: A forced move is chosen and previewed
The page SHALL offer a toggle for `--force`, off by default. A forced move SHALL be previewed with the toggle on before it can run, and the engine SHALL refuse a move whose force value differs from the latest preview.

#### Scenario: Forced
- **WHEN** the user turns the force toggle on and previews the same move
- **THEN** the preview shows the findings as let through, the move button is offered, and the move runs with `--force`

#### Scenario: Force changed after the preview
- **WHEN** a client asks to move with a different force value than the latest preview
- **THEN** it is refused and nothing changes

#### Scenario: Private target
- **WHEN** the target is private and the toggle is on
- **THEN** the move runs as an unforced one, because no check applied
