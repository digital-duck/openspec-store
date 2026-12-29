# change-worktrees Specification

## Purpose

Lets several changes of one cloned repo be worked on at the same time, each in its own folder and branch, and shows where they would collide.

## Requirements

### Requirement: Each change of a cloned repo has its own worktree
For a repo whose code was cloned from a URL into the configured clone folder, the system SHALL run each turn of an open change in a git worktree of that change, on a branch named after it, and SHALL create it at the change's first turn. A turn with no change selected SHALL run in the clone.

#### Scenario: First turn of a change
- **WHEN** the user sends a message with a change selected that has no worktree
- **THEN** a worktree and branch are created from the remote's default branch and the agent works there

#### Scenario: Later turn
- **WHEN** the change already has a worktree
- **THEN** it is used again with the work it holds

#### Scenario: The branch already exists
- **WHEN** the change has no worktree but its branch exists locally or on the remote
- **THEN** the worktree continues that branch

#### Scenario: Archived change without a worktree
- **WHEN** a message is sent about an archived change that has no worktree
- **THEN** none is created and the agent works in the clone

### Requirement: The developer's own folder is worked in directly
The system SHALL NOT create a worktree for a repo registered from an existing folder, or for one whose OpenSpec documents are inside its code folder. Such a repo SHALL keep one conversation and one turn at a time.

#### Scenario: Own folder
- **WHEN** the user applies a change of a repo registered from a folder outside the clone folder
- **THEN** the agent works in that folder and no branch is created

### Requirement: A worktree that cannot be made stops the turn
When a worktree cannot be created, the system SHALL end the turn with the reason and SHALL NOT let the agent work elsewhere instead. When only the remote cannot be reached, it SHALL go on from what the clone has and say so.

#### Scenario: Creation fails
- **WHEN** git refuses to create the worktree
- **THEN** no agent starts, the reason is shown and a later message tries again

#### Scenario: Remote not reachable
- **WHEN** the clone cannot be updated
- **THEN** the turn runs and the user is told that the starting point may be old

### Requirement: Missing files are named, not copied
On creating a worktree, the system SHALL list the files the clone has that git does not carry over: ignored, untracked and changed ones. It SHALL NOT copy them or show their content.

#### Scenario: An environment file
- **WHEN** the clone has an ignored `.env` and a worktree is created
- **THEN** the user is told that `.env` is missing there, and the worktree does not contain it

### Requirement: Overlapping work is warned about
For a cloned repo, the system SHALL warn on a change when another open change modifies the same spec, and when another change's worktree touches the same files, naming both. A warning SHALL NOT prevent or delay anything.

#### Scenario: Same spec
- **WHEN** two open changes both have a delta for `agent-console`
- **THEN** each shows a warning naming the other and that spec, before any code is written

#### Scenario: Same file
- **WHEN** the worktrees of two changes both changed `api.py`, committed or not
- **THEN** each shows a warning naming the other and that file once the turn has ended

#### Scenario: Warned and going on
- **WHEN** a warning is shown and the user clicks Apply
- **THEN** the turn starts

### Requirement: A worktree is removed after the merge
The system SHALL remove a worktree and its local branch only when the user asks, the change is archived, GitHub reports its pull request merged at the commit the branch holds, and nothing in it is uncommitted. It SHALL name the ignored files that will be lost and ask for confirmation. There SHALL be no way to override these conditions in the page.

#### Scenario: Merged and archived
- **WHEN** the user confirms removal of the worktree of an archived change whose pull request was merged, also by squashing
- **THEN** the folder and the local branch are gone

#### Scenario: Work would be lost
- **WHEN** the worktree has uncommitted files, or commits made after the merged one
- **THEN** it is kept and the reason is shown

#### Scenario: The merge cannot be confirmed
- **WHEN** GitHub cannot be asked, or knows no merged pull request for the branch
- **THEN** the worktree is kept and the page shows how to remove it by hand

#### Scenario: Removed by hand
- **WHEN** a worktree folder was deleted outside the system and the change is worked on again
- **THEN** a worktree is created again without an error
