## ADDED Requirements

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

#### Scenario: Force changed after the preview
- **WHEN** a client asks to move with a different force value than the latest preview
- **THEN** it is refused and nothing changes

#### Scenario: Private target
- **WHEN** the target is private and the toggle is on
- **THEN** the move runs as an unforced one, because no check applied
