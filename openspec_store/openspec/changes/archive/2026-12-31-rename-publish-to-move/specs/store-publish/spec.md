## RENAMED Requirements

- FROM: `### Requirement: Publish moves a store between checkouts`
- TO: `### Requirement: A store moves between checkouts`
- FROM: `### Requirement: Publish refuses when it cannot be done cleanly`
- TO: `### Requirement: A move refuses when it cannot be done cleanly`
- FROM: `### Requirement: A failed publish leaves both checkouts as they were`
- TO: `### Requirement: A failed move leaves both checkouts as they were`
- FROM: `### Requirement: The store's files are audited before publishing`
- TO: `### Requirement: The store's files are audited before moving`

## MODIFIED Requirements

### Requirement: A store moves between checkouts
`openspec-store move <id>` SHALL move the store `<id>` from a source checkout to a target checkout, so that afterwards the store is live in the target only. `--from` and `--to` MAY name any two checkouts. The command SHALL NOT push either checkout.

#### Scenario: Default checkouts
- **WHEN** `--from` and `--to` are not given
- **THEN** the source is the checkout where `<id>` is registered on this machine and the target is the checkout that holds the `openspec-store` tooling store

#### Scenario: Store moves
- **WHEN** `move zinet` runs with a source and a target checkout and every check passes
- **THEN** `<target>/zinet/` holds the store's files, `openspec store list` shows `zinet` at that path, and `<source>/zinet/` no longer exists

#### Scenario: Between two private checkouts
- **WHEN** `move zinet --from A --to B` runs and B's repo is private
- **THEN** the store moves without the visibility check or the audit

#### Scenario: Code repo keeps its pointer
- **WHEN** a store is moved
- **THEN** the id is unchanged, so the code repo's `store:` line still resolves without being edited

#### Scenario: Source keeps an archived copy
- **WHEN** a store is moved
- **THEN** the source checkout holds its folder under `ARCHIVE/<date>-<id>/` together with the registry entry it had plus `moved_to` and `moved_on`, and the entry is no longer in the source's registry or README table

#### Scenario: Nothing is pushed
- **WHEN** a store is moved
- **THEN** no `git push` runs in either checkout

### Requirement: A move refuses when it cannot be done cleanly
`move` SHALL fail before changing anything when: `<id>` is not registered or its folder is missing from the source; the target already has a folder or registry entry for `<id>`; the source and the target are the same checkout; the store's folder in the source has uncommitted changes; or the target is not a git checkout holding a store registry.

#### Scenario: Unknown id
- **WHEN** `move nosuch` runs
- **THEN** it fails, names the id, and changes nothing

#### Scenario: Target already has the store
- **WHEN** the target has a folder `<id>/`
- **THEN** it fails and changes nothing in either checkout

#### Scenario: Uncommitted changes in the source store
- **WHEN** files under the store's folder in the source are modified or untracked
- **THEN** it fails, lists them, and changes nothing

### Requirement: The code repo must be public
When the checks apply, `move` SHALL check that the store's code repo is public, using the `url` in the source registry entry, and SHALL fail when the repo is not public, has no url, or its visibility cannot be determined. `--force` SHALL skip this check.

#### Scenario: Private repo
- **WHEN** the code repo's visibility is private and the target is public
- **THEN** it fails and says the repo is private

#### Scenario: No url or no way to check
- **WHEN** the registry entry has no url, or the visibility lookup fails, and the target is public
- **THEN** it fails and says the visibility could not be confirmed

#### Scenario: Forced
- **WHEN** `--force` is given, the target is public and the repo is private
- **THEN** the visibility check is skipped and the output says it was skipped

### Requirement: The store's files are audited before moving
When the checks apply, `move` SHALL scan every text file in the store's folder, including `decisions.yaml`, report each finding with its file, line and kind, and stop on any finding unless `--force` is given. The kinds are credentials, home-folder paths, personal emails and references to non-public repos.

#### Scenario: Clean store
- **WHEN** the scan finds nothing
- **THEN** the audit passes

#### Scenario: Finding
- **WHEN** a file in the store contains `/home/<user>/` or a token pattern and the target is public
- **THEN** the command fails, lists `file:line` and the kind of each finding, and changes nothing

#### Scenario: Credential patterns
- **WHEN** a file contains a private-key header, a well-known provider's access token or API key, or a bearer token
- **THEN** it is reported as a credential

#### Scenario: Personal email
- **WHEN** a file contains an email address that is not a `noreply` or `example` address
- **THEN** it is reported as a personal email

#### Scenario: Reference to a private repo
- **WHEN** a file names the url of another registered store's code repo that is private
- **THEN** it is reported as a finding

#### Scenario: Forced
- **WHEN** `--force` is given and the target is public
- **THEN** the findings are still printed, the move goes on, and both commit messages say it was forced

### Requirement: Check and dry run change nothing
`move --check` SHALL run the refusal checks, the target lookup, and, when they apply, the visibility check and the audit, print the result, and exit non-zero if any would stop the move. `move --dry-run` SHALL do the same and also print every step it would take. Neither SHALL write to either checkout, the registration or the locations file.

#### Scenario: Check
- **WHEN** `move zinet --check` runs
- **THEN** both checkouts, the registry and the registration are byte-for-byte unchanged and the exit code says whether the checks pass

#### Scenario: Dry run
- **WHEN** `move zinet --dry-run` runs
- **THEN** it lists the copy, the registration, the archive, the registry edits and the two commits, and writes nothing

### Requirement: The target receives the store as one fresh commit
The target checkout SHALL record the moved store in one commit without any earlier history of the store, and the source checkout SHALL record the archive and registry removal in one commit. A commit SHALL include only the paths the move touched.

#### Scenario: Commit subjects
- **WHEN** a store is moved
- **THEN** the target's subject is `<id>: move: from <source name>` and the source's is `<id>: move: to <target name>`

#### Scenario: One commit each
- **WHEN** a store is moved
- **THEN** the target has exactly one new commit and the source has exactly one new commit

#### Scenario: Unrelated work is untouched
- **WHEN** the source has other modified files outside the store
- **THEN** they remain modified and uncommitted afterwards

#### Scenario: Skipping commits
- **WHEN** `--no-commit` is given
- **THEN** the changes are left in the working trees, staged, and no commit is made

### Requirement: The recorded code folder follows the store
When the source's locations file records a code folder for `<id>`, `move` SHALL record the same folder for `<id>` in the target's locations file and remove it from the source's.

#### Scenario: Location moves
- **WHEN** `<id>` has a code folder recorded in the source
- **THEN** the target's locations file has the same path for `<id>` and the source's has none

### Requirement: A failed move leaves both checkouts as they were
If any step fails after the first write, `move` SHALL undo the steps already done, so that the source store is registered and present, the target has no folder or registry entry for `<id>`, and neither checkout has a new commit. If undoing itself fails, the command SHALL say which steps remain.

#### Scenario: Registration fails
- **WHEN** re-registering `<id>` at the target fails after the folder was copied
- **THEN** the copy is removed from the target, `<id>` is registered at the source path, and the command exits non-zero with the reason

#### Scenario: Commit fails
- **WHEN** a commit in either checkout fails
- **THEN** both checkouts and the registration are restored to the state before the command

## ADDED Requirements

### Requirement: The visibility check and the audit protect a public target
`move` SHALL ask `gh` for the visibility of the target checkout's `origin` remote. When it is private or internal, `move` SHALL skip the code-repo visibility check and the audit and say so. When it is public, has no `origin`, or cannot be read, `move` SHALL run both. The report SHALL show a `target` line.

#### Scenario: Private target
- **WHEN** the target's `origin` is private
- **THEN** the report says the visibility check and the audit were not needed, the code repo is not looked up, and the move goes ahead

#### Scenario: Public target
- **WHEN** the target's `origin` is public
- **THEN** the code-repo visibility check and the audit run as for any public target

#### Scenario: No remote or unreadable
- **WHEN** the target has no `origin`, or `gh` fails
- **THEN** both checks run and the `target` line says it is not known to be private
