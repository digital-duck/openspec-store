## ADDED Requirements

### Requirement: Sync Now answers the archive's sync question ahead of time
The Console SHALL offer a Sync Now setting next to Accept All. While it is on, an Archive request, for one change or for each change of a ticked batch, SHALL tell the agent to sync the change's specs into the main specs now and not to ask whether to sync. Only the user SHALL turn it on.

#### Scenario: One change
- **WHEN** Sync Now is on and the user clicks Archive for a change
- **THEN** the request sent to the agent says to sync the specs now without asking, and the button's hint shows that request

#### Scenario: Batch
- **WHEN** Sync Now is on and the user archives three ticked changes
- **THEN** the request for each of the three says to sync now without asking, and the user answers no sync question

#### Scenario: Off by default
- **WHEN** Sync Now has not been turned on in the conversation
- **THEN** the Archive request does not mention syncing and the agent asks as before

### Requirement: Sync Now is separate from Accept All and decides only the sync question
Accept All keeps answering permission requests in every turn, Archive included, and Sync Now answers only the sync question of an Archive. Sync Now SHALL NOT turn Accept All on, and Accept All SHALL NOT turn Sync Now on. Sync Now SHALL NOT answer any other question or permission request: a change whose specs cannot be synced, or any other question, still waits for the user. The setting SHALL belong to the conversation it is turned on in, SHALL carry from one change of a running queue to the next, and SHALL be off after a new conversation or an engine restart.

#### Scenario: Independent of Accept All
- **WHEN** the user turns Sync Now on while Accept All is off
- **THEN** permission requests still wait, and Accept All stays off

#### Scenario: Hands-off archive
- **WHEN** both Accept All and Sync Now are on and a batch is archived
- **THEN** the archive's commands run without asking and the sync question is not asked

#### Scenario: Other questions still wait
- **WHEN** Sync Now is on and the agent asks anything else, or the specs of a change cannot be synced
- **THEN** the question waits for the user's answer

#### Scenario: Carried through a queue
- **WHEN** Sync Now is on when an archive queue starts
- **THEN** it stays on for every later change of the queue, and is off in a new conversation
