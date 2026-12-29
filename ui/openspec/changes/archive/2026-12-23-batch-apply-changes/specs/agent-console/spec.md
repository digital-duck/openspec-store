## ADDED Requirements

### Requirement: Several changes can be applied in one go
The Console SHALL offer a checkbox beside each in-progress change in the Changes list, and when two or more are ticked, Apply SHALL apply them one after another in the order the list shows them, each as its own turn with that change selected and in a new agent conversation. With none or one ticked, Apply SHALL act on the selected change as before. Changes that are planned, ready to archive or archived SHALL NOT offer a checkbox.

#### Scenario: Ticked changes run in order
- **WHEN** the user ticks three in-progress changes and clicks Apply
- **THEN** the engine runs an apply turn for each in list order, the next one starting only after the previous finished

#### Scenario: Nothing ticked
- **WHEN** no box is ticked and the user clicks Apply
- **THEN** only the selected change is applied, in the current conversation

#### Scenario: Each change starts clean
- **WHEN** the queue moves to the next change
- **THEN** that turn does not continue the previous change's agent conversation, and its log entries name its own change

#### Scenario: Only in-progress changes can be ticked
- **WHEN** the Changes list shows planned, ready-to-archive and archived changes
- **THEN** none of them has a checkbox

### Requirement: The queue stops on trouble
The engine SHALL stop the rest of a batch when a turn fails, is stopped or ends in an error, and SHALL NOT start later changes. Stop SHALL cancel the running turn and the remaining queue. The Console SHALL show which change the queue reached, which finished and which were not run.

#### Scenario: A turn fails
- **WHEN** the second of three queued turns fails
- **THEN** the third is not started and the Console shows the first as finished, the second as failed and the third as not run

#### Scenario: Stop
- **WHEN** the user clicks Stop while the first of three turns runs
- **THEN** that turn is stopped, the other two do not start, and earlier log entries remain

#### Scenario: Engine restart
- **WHEN** the engine restarts during a batch
- **THEN** the queue is not resumed and nothing of it is shown afterwards; the log keeps what each finished turn did

### Requirement: An unattended queue says what it will wait for
The Console SHALL show progress of a running queue (which change, how many of how many) and, when two or more changes are ticked and Accept All is off, SHALL warn that the queue will wait at each permission request and agent question. The warning SHALL NOT prevent the queue from starting, and the Console SHALL NOT turn Accept All on by itself.

#### Scenario: Accept All off
- **WHEN** two changes are ticked and Accept All is off
- **THEN** Apply is enabled and a note says the queue will wait for answers

#### Scenario: Accept All on
- **WHEN** Accept All is on when the queue starts, and a request in a queued turn looks destructive
- **THEN** Accept All stays on for the later changes of the queue, and the destructive call still waits for the user, as for any single turn

#### Scenario: Progress
- **WHEN** the second of three turns is running
- **THEN** the Console shows that change as running, "2 of 3"
