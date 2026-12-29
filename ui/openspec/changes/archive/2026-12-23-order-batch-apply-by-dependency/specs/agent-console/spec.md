# Spec Delta

## MODIFIED Requirements

### Requirement: Several changes can be applied in one go
The Console SHALL offer a checkbox beside each in-progress change in the Changes list, and when two or more are ticked, Apply SHALL apply them one after another, each as its own turn with that change selected and in a new agent conversation. They SHALL run in the order the list shows them, except that a ticked change SHALL run after every ticked change it states it must start after. With none or one ticked, Apply SHALL act on the selected change as before. Changes that are planned, ready to archive or archived SHALL NOT offer a checkbox.

#### Scenario: Ticked changes run in order
- **WHEN** the user ticks three in-progress changes that state no prerequisites and clicks Apply
- **THEN** the engine runs an apply turn for each in list order, the next one starting only after the previous finished

#### Scenario: A prerequisite runs first
- **WHEN** `a` and `b` are ticked and the `tasks.md` of `a` says "Start after `b` is done."
- **THEN** the turn for `b` runs before the turn for `a`

#### Scenario: Nothing ticked
- **WHEN** no box is ticked and the user clicks Apply
- **THEN** only the selected change is applied, in the current conversation

#### Scenario: Each change starts clean
- **WHEN** the queue moves to the next change
- **THEN** that turn does not continue the previous change's agent conversation, and its log entries name its own change

#### Scenario: Only in-progress changes can be ticked
- **WHEN** the Changes list shows planned, ready-to-archive and archived changes
- **THEN** none of them has a checkbox

## ADDED Requirements

### Requirement: A queued change waits for its prerequisites
Before starting a queued change, the engine SHALL check each change named on the "Start after" line of its `tasks.md`. A prerequisite is done when it is archived or all of its tasks are ticked. When one is not done, the engine SHALL NOT start the change, SHALL show it as skipped with the prerequisite and the reason, and SHALL go on with the queue. A skipped change SHALL NOT add a turn to the log. Single Apply SHALL NOT be affected.

#### Scenario: Prerequisite not done
- **WHEN** `a` must start after `b`, `b` has an unticked task and only `a` and an unrelated `c` are ticked
- **THEN** `a` is shown as skipped naming `b`, and `c` is applied

#### Scenario: Prerequisite finished earlier in the same queue
- **WHEN** `a` must start after `b`, both are ticked and the turn for `b` leaves all its tasks ticked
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
