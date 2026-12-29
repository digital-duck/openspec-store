# Spec Delta

## MODIFIED Requirements

### Requirement: Several changes can be applied in one go
The Console SHALL offer a checkbox beside each in-progress change and each ready-to-archive change in the Changes list, and when two or more are ticked, Apply SHALL apply the ticked in-progress ones one after another, each as its own turn with that change selected and in a new agent conversation. They SHALL run in the order the list shows them, except that a ticked change SHALL run after every ticked change it states it must start after. With none or one ticked, Apply SHALL act on the selected change as before. Planned and archived changes SHALL NOT offer a checkbox.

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
- **WHEN** the Changes list shows planned and archived changes
- **THEN** neither has a checkbox, while in-progress and ready-to-archive changes do

## ADDED Requirements

### Requirement: Several changes can be archived in one go
When two or more changes are ticked, Archive SHALL archive the ticked ready-to-archive ones one after another, each as its own turn with that change selected and in a new agent conversation. They SHALL run in list order, except that a ticked change SHALL run after every ticked change it states it must start after. With none or one ticked, Archive SHALL act on the selected change as before.

#### Scenario: Ticked changes are archived in order
- **WHEN** the user ticks three ready-to-archive changes that state no prerequisites and clicks Archive
- **THEN** the engine runs an archive turn for each in list order, the next one starting only after the previous finished

#### Scenario: Nothing ticked
- **WHEN** no box is ticked and the user clicks Archive
- **THEN** only the selected change is archived, in the current conversation

### Requirement: A button acts only on ticked changes of its kind
Apply SHALL act only on ticked in-progress changes and Archive only on ticked ready-to-archive ones. Each other ticked change SHALL be shown as skipped with its state as the reason and SHALL NOT add a turn to the log. When two or more are ticked, the button SHALL act on the ticked changes that match, even if only one does, and SHALL NOT act on the selected change.

#### Scenario: Apply skips a ready-to-archive change
- **WHEN** two in-progress changes and one ready-to-archive change are ticked and the user clicks Apply
- **THEN** the two in-progress changes are applied and the ready-to-archive one is shown as skipped with its state

#### Scenario: Archive skips an in-progress change
- **WHEN** two ready-to-archive changes and one in-progress change are ticked and the user clicks Archive
- **THEN** the two ready-to-archive changes are archived and the in-progress one is shown as skipped with its state

#### Scenario: One match is still a queue
- **WHEN** one ready-to-archive and one in-progress change are ticked, another change is selected, and the user clicks Archive
- **THEN** only the ticked ready-to-archive change is archived, the in-progress one is shown as skipped, and the selected change is not archived

### Requirement: The Archive queue keeps the main specs consistent
The engine SHALL run the archive turns of a queue one at a time and SHALL treat each as writing the repo's main specs, so that no other archive of that repo runs at the same moment. It SHALL stop at the first turn that fails or is stopped, as for Apply, and SHALL NOT check "Start after" prerequisites beyond ordering. The Console SHALL show progress as "Archiving N of M" and, when Accept All is off, the note that the queue will wait at each permission request and question.

#### Scenario: Another archive is running
- **WHEN** an archive turn of the repo runs outside the queue and the user starts an Archive queue
- **THEN** the queue is refused and names the running archive

#### Scenario: An archive fails
- **WHEN** the second of three archive turns fails
- **THEN** the third is not started and the Console shows the first as finished, the second as failed and the third as not run

#### Scenario: Progress
- **WHEN** the second of three archive turns is running
- **THEN** the Console shows that change as running, "Archiving 2 of 3"
