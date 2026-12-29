# Spec Delta

## ADDED Requirements

### Requirement: The chat belongs to the selected change in a cloned repo
Where changes have their own worktrees, the Console SHALL show the conversation of the selected change and the branch it works on, and with no change selected the one for the repo.

#### Scenario: Selecting another change
- **WHEN** the user selects another change
- **THEN** its conversation is shown, and a turn running in the first goes on

#### Scenario: Own folder
- **WHEN** the repo is worked in directly
- **THEN** the conversation stays the same when another change is selected

### Requirement: Work elsewhere in the repo is visible
The Console SHALL show which other changes of the repo have a turn running and which wait for an answer, with a link to each.

#### Scenario: A prompt in another change
- **WHEN** the user looks at `add-foo` and the agent asks for permission in `add-bar`
- **THEN** the page shows within a few seconds that `add-bar` is waiting, and the link opens it with the request

### Requirement: A queue shares a cloned repo
Where changes have their own worktrees, a running queue SHALL NOT block turns of changes that are not in it. A turn SHALL be refused for a change still waiting in the queue, and a queue SHALL NOT start while a turn runs for one of its changes.

#### Scenario: Another change during a queue
- **WHEN** a queue of `a` and `b` runs and the user sends a message for `c`
- **THEN** the turn for `c` runs beside it

#### Scenario: A change still in the queue
- **WHEN** `b` waits in the queue and the user sends a message for `b`
- **THEN** it is refused, naming the queue

### Requirement: An unmerged prerequisite is not done
Where changes have their own worktrees, a prerequisite that still has a branch SHALL count as unmerged until GitHub reports that branch merged, because a new worktree would lack its code.

#### Scenario: Prerequisite not merged
- **WHEN** `a` must start after `b`, changes have their own worktrees, and all tasks of `b` are ticked but its branch is not merged
- **THEN** `a` is shown as skipped, saying that `b` is not merged yet

#### Scenario: Merge not confirmed
- **WHEN** GitHub cannot be asked about the branch of `b`
- **THEN** `a` is shown as skipped, saying that the merge of `b` could not be confirmed

## MODIFIED Requirements

### Requirement: A queued change waits for its prerequisites
Before starting a queued change, the engine SHALL check each change named on the "Start after" line of its `tasks.md`. A prerequisite is done when it is archived or all of its tasks are ticked, and it is not unmerged. When one is not done, the engine SHALL NOT start the change, SHALL show it as skipped with the prerequisite and the reason, and SHALL go on with the queue. A skipped change SHALL NOT add a turn to the log. Single Apply SHALL NOT be affected.

#### Scenario: Prerequisite not done
- **WHEN** `a` must start after `b`, `b` has an unticked task and only `a` and an unrelated `c` are ticked
- **THEN** `a` is shown as skipped naming `b`, and `c` is applied

#### Scenario: Prerequisite finished earlier in the same queue
- **WHEN** `a` must start after `b`, both are ticked, the repo is worked in directly and the turn for `b` leaves all its tasks ticked
- **THEN** `a` is applied after it

#### Scenario: Prerequisite left unfinished
- **WHEN** `a` must start after `b`, both are ticked and the turn for `b` ends with a task still open
- **THEN** `a` is shown as skipped with `b` and its task count

#### Scenario: Changes that wait for each other
- **WHEN** two ticked changes each state they start after the other
- **THEN** neither starts, both are shown as skipped, and the rest of the queue runs

#### Scenario: Unknown prerequisite
- **WHEN** a "Start after" line names something that is neither an active nor an archived change
- **THEN** the change is shown as skipped naming it
