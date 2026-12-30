# archive-gate Specification

## Purpose

Checks, before a change is archived, that its blueprint patch, code, tests and task list agree, so the blueprint cannot silently fall behind the code.

## Requirements

### Requirement: Gate command
`appgraph gate` SHALL take a change folder, the app's blueprint folder and a base git ref, run every check below, print one pass or fail line per check with the reason, and exit 1 if any check fails, and SHALL change no file.

#### Scenario: All pass
- **WHEN** every check passes
- **THEN** the exit status is 0 and each check is listed as passed

#### Scenario: One fails
- **WHEN** any check fails
- **THEN** the exit status is 1 and the other checks are still run and listed

### Requirement: Patch has landed
The gate SHALL fail when a file under the change's `blueprint/` (other than the plan) is absent from the app's blueprint folder or differs from it.

#### Scenario: Landed
- **WHEN** each patch file is identical to the app's file at the same relative path
- **THEN** the check passes

#### Scenario: Not copied
- **WHEN** a patch file differs from the app's file
- **THEN** the check fails and names the file

### Requirement: Blueprint validates
The gate SHALL run the full blueprint validation on the app's blueprint and fail on any error.

#### Scenario: Broken contract
- **WHEN** the blueprint has a call-contract error
- **THEN** the check fails and shows it

### Requirement: No unknown scenario ids
The gate SHALL run the scenario trace for the change's capabilities and fail when any covered id matches no scenario.

#### Scenario: Stale id
- **WHEN** a verification entry names an id that no longer exists
- **THEN** the check fails and names the id and node

#### Scenario: Uncovered only
- **WHEN** some scenarios are uncovered but no id is unknown
- **THEN** the check passes with a note listing them

### Requirement: Tasks complete
The gate SHALL fail when `tasks.md` has an unticked task, or when `appgraph tasks --check` finds the plan and `tasks.md` out of step.

#### Scenario: Open task
- **WHEN** a task in `tasks.md` is not ticked
- **THEN** the check fails and lists it

#### Scenario: The gate's own task
- **WHEN** the only unticked task is the one whose text runs `appgraph gate`
- **THEN** the check passes, since that task is ticked only after the gate has passed

### Requirement: Code maps to nodes
The gate SHALL list the files changed in the code repo since the base ref and fail for any file that is owned by a blueprint node (its `file:`) when that node is not among those the patch touched, and for any non-test source file that no node owns, except paths on an ignore list given by the blueprint.

#### Scenario: Node not updated
- **WHEN** `app/security.py` changed and its node is not in the patch
- **THEN** the check fails and names the file and node

#### Scenario: Unowned file
- **WHEN** a changed source file is owned by no node and is not ignored
- **THEN** the check fails and names the file

#### Scenario: Test file
- **WHEN** only test files changed for a node
- **THEN** the check does not fail on them
