# checkout-setup Specification

## Purpose

Lets someone create the folder that holds their repo stores, connect one that exists, and keep it backed up to a git remote.

## Requirements

### Requirement: A checkout can be created
`setup` SHALL create an empty store checkout, at `~/openspec/my-store` when no folder is given, as a git repo in which `register` works. Code locations SHALL be ignored by git.

#### Scenario: Default folder
- **WHEN** `setup` runs without a folder
- **THEN** `~/openspec/my-store` is a git repo with a registry, a README table and one commit

#### Scenario: Ready for a repo
- **WHEN** a repo is registered with the new checkout as `--store`
- **THEN** its store is created there and the README table names it
- **AND** git does not see the recorded location

#### Scenario: Folder in use
- **WHEN** the folder exists and is not empty
- **THEN** the command fails and changes nothing

#### Scenario: Commit not possible
- **WHEN** git refuses the first commit
- **THEN** the checkout is kept and the output says why it was not committed

### Requirement: An existing checkout can be connected
`connect` SHALL accept a folder or a git URL, clone a URL that is not cloned yet, and register the checkout's stores with OpenSpec: all, only those named, or none. Archived stores SHALL be left out.

#### Scenario: Another machine
- **WHEN** the URL of a checkout with two stores is connected
- **THEN** it is cloned under `~/openspec` and both stores are registered

#### Scenario: Only some
- **WHEN** one store id is named
- **THEN** only that store is registered and the others are listed as available

#### Scenario: None
- **WHEN** it is asked to register none
- **THEN** the checkout is cloned, its stores are listed and nothing is registered

#### Scenario: Unknown id
- **WHEN** a named id is not in the checkout
- **THEN** the command fails and registers nothing

#### Scenario: Id registered elsewhere
- **WHEN** OpenSpec already lists an id at another folder
- **THEN** that registration is unchanged and the store is reported as skipped with that folder

#### Scenario: Not a checkout
- **WHEN** the folder holds no store and no registry
- **THEN** the command fails and registers nothing

### Requirement: Backup state can be read
`backup` SHALL report a checkout's remote, its uncommitted files, the number of commits not pushed, and whether it is backed up, without changing anything.

#### Scenario: No remote
- **WHEN** the checkout has no remote
- **THEN** it is reported as not backed up

#### Scenario: Work not pushed
- **WHEN** there are uncommitted files or commits the remote lacks
- **THEN** it is reported as not backed up, with both

### Requirement: A checkout can be backed up on request
`backup` SHALL set the remote it is given and, with `--push`, commit uncommitted files and push the current branch. It SHALL NOT force a push, and SHALL NOT replace a different remote.

#### Scenario: First backup
- **WHEN** a new checkout is given the URL of an empty private repo and `--push`
- **THEN** its files are committed and pushed, and it is reported as backed up

#### Scenario: Another remote is set
- **WHEN** the checkout already has a different remote
- **THEN** the command fails and the remote is unchanged

#### Scenario: Remote has other commits
- **WHEN** the remote refuses the push
- **THEN** the command fails with git's message and the commits stay in the checkout

### Requirement: Nothing is pushed to a public repo by accident
A push SHALL be refused when the remote repo is public or its visibility cannot be found out, unless `--allow-public` is given. The refusal SHALL say which of the two it is.

#### Scenario: Public
- **WHEN** the remote is a public repo and `--push` is given alone
- **THEN** nothing is committed or pushed and the message says the repo is public

#### Scenario: Unknown
- **WHEN** `gh` is missing or cannot read the repo
- **THEN** nothing is committed or pushed and the message says why it is unknown

#### Scenario: Allowed
- **WHEN** `--allow-public` is given too
- **THEN** the push goes ahead

### Requirement: The setup commands suit other programs
`setup`, `connect` and `backup` SHALL print JSON on request, SHALL refuse a URL that carries a password or token, and `setup` and `connect` SHALL change nothing with `--dry-run`.

#### Scenario: URL with a token
- **WHEN** a URL that carries a token is given
- **THEN** the command fails, runs no git command with it, and does not print the token

#### Scenario: Dry run
- **WHEN** `setup` or `connect` runs with `--dry-run`
- **THEN** it says what would happen, and no folder, clone or registration is made
