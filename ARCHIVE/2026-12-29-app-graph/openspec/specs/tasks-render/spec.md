# tasks-render Specification

## Purpose

Produces the `tasks.md` that OpenSpec consumes from an app-graph task plan, keeps the progress already recorded in it, and detects when the two files disagree.

## Requirements

### Requirement: Render to OpenSpec format
`appgraph tasks --render` SHALL write `tasks.md` in the change folder with one `## N. <group>` heading per plan group and one `- [ ] N.M <title>` line per task, in the plan's build order, each line stating how the task is verified and ending with a comment holding the task's id.

#### Scenario: Groups and numbers
- **WHEN** a plan has two groups with two tasks each
- **THEN** `tasks.md` has headings 1 and 2 and tasks numbered 1.1, 1.2, 2.1 and 2.2

#### Scenario: Valid for OpenSpec
- **WHEN** the file is rendered
- **THEN** `openspec validate` on the change accepts it and `openspec status` counts its tasks

#### Scenario: Manual task
- **WHEN** the plan has a manual task
- **THEN** it is rendered like the others

### Requirement: Archive before overwrite
Before replacing an existing `tasks.md` whose content differs from what would be written, the command SHALL copy it to `tasks-<YYYYMMDD-HHMMSS>.md` in the same folder, and SHALL NOT overwrite or delete an earlier archived copy.

#### Scenario: Existing file
- **WHEN** `tasks.md` exists with different content
- **THEN** a timestamped copy with the old content exists after the command, and `tasks.md` is the new render

#### Scenario: Same content
- **WHEN** the render equals the existing file
- **THEN** nothing is copied and nothing is rewritten

#### Scenario: Stub from propose
- **WHEN** `tasks.md` is the list `openspec propose` wrote, with no task ids
- **THEN** it is archived and replaced, and the command says no ticks were carried over

### Requirement: Carry over progress
The new `tasks.md` SHALL mark as done every task whose id was ticked in the file it replaces, and SHALL begin with a line naming the archived file.

#### Scenario: Ticked task kept
- **WHEN** task `notes_screen` was ticked in the old file and still exists in the plan
- **THEN** it is ticked in the new file

#### Scenario: Task gone
- **WHEN** a ticked task is no longer in the plan
- **THEN** the command lists it as dropped and does not tick anything for it

#### Scenario: Pointer
- **WHEN** an archived copy was made
- **THEN** the first line below the title names that copy

### Requirement: Consistency check
`appgraph tasks --check` SHALL report the task ids that appear in `tasks.md` and not in the plan and the reverse, and SHALL exit 1 when there are any, and SHALL change no file.

#### Scenario: Hand-added task
- **WHEN** someone adds a checkbox line with no id to `tasks.md`
- **THEN** the check reports it as not in the plan

#### Scenario: In step
- **WHEN** the two files list the same ids
- **THEN** the exit status is 0

### Requirement: Nothing else is written
Rendering SHALL write only `tasks.md` and the timestamped copy, and SHALL leave the plan, the blueprint patch and every other OpenSpec file as they were.

#### Scenario: Files touched
- **WHEN** `--render` succeeds
- **THEN** the only files created or changed are `tasks.md` and at most one `tasks-*.md`
