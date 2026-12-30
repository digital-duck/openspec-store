# agent-console Specification

## Purpose

Lets the developer drive the OpenSpec workflow with a coding agent from one page, in whatever order they choose.

## Requirements

### Requirement: Chat beside the work
The Console SHALL offer a chat with the agent in the sidebar for the selected repo, keeping the list and document panes visible. On a screen 640 px wide or less the sidebar is a drawer that the user opens and closes over the page.

#### Scenario: Send a message
- **WHEN** the user sends a message
- **THEN** the reply and the agent's actions appear in the chat as they happen

#### Scenario: No code location
- **WHEN** the selected repo has no known code folder
- **THEN** the chat is disabled with the `graph-store register` command to run, and browsing still works

#### Scenario: Switching repo
- **WHEN** the user picks another repo
- **THEN** the chat shows that repo's conversation

### Requirement: The chat follows the phase of the work
The Console SHALL show the selected change and its phase (explore, design, build or archive) and tell the agent both with each message. The phase SHALL be derived from the change's files and the log, and SHALL NOT prevent anything.

#### Scenario: Nothing to build yet
- **WHEN** no change is selected, or the selected one holds only `explore.md`
- **THEN** the phase is explore

#### Scenario: Planning
- **WHEN** the change has planning documents, no task is done and it has not been applied
- **THEN** the phase is design

#### Scenario: Implementing
- **WHEN** the change has been applied, or some of its tasks are done, and tasks remain
- **THEN** the phase is build

#### Scenario: Finished
- **WHEN** all tasks are done or the change is archived
- **THEN** the phase is archive

#### Scenario: Selection changes
- **WHEN** the user selects another change
- **THEN** the shown phase follows it and the conversation continues

### Requirement: The user answers the agent
The Console SHALL show each pending permission request and agent question, and send the user's answer.

#### Scenario: Permission
- **WHEN** the agent asks to run a command that is not already allowed
- **THEN** the command is shown in full with Allow once, Allow for this session and Deny

#### Scenario: Question
- **WHEN** the agent asks a question with options
- **THEN** the options are shown and the chosen one is sent

### Requirement: The view follows the files
After each agent turn the Console SHALL show the repo's current changes and documents.

#### Scenario: Task ticked
- **WHEN** the agent completes a task during Apply
- **THEN** the task counts and documents update without pressing Refresh

### Requirement: Thin client
The Console SHALL hold no rules of its own and SHALL NOT read the database, git or the repo's files directly.

#### Scenario: Engine unreachable
- **WHEN** the engine cannot be reached
- **THEN** the page shows a clear error and does not crash

### Requirement: Every open page shows the current state
An open Console SHALL show, within a few seconds and without being clicked, what changed elsewhere for its repo: a turn starting or ending, new messages, a waiting permission request or question, Accept All being turned on or off, and a new conversation. When nothing changed, the page SHALL NOT be redrawn.

#### Scenario: Accept All turned on in another tab
- **WHEN** the user turns on Accept All in one tab
- **THEN** another idle tab of that repo shows it on

#### Scenario: A turn started elsewhere
- **WHEN** a turn starts in one tab
- **THEN** another tab shows it running and can stop it

#### Scenario: Nothing happened
- **WHEN** nothing changes for a repo
- **THEN** what the user is reading or typing is left alone

### Requirement: Several changes can be applied in one go
The Console SHALL offer a checkbox beside each in-progress change and each ready-to-archive change in the Changes list, and when two or more are ticked, Apply SHALL apply the ticked in-progress ones one after another, each as its own turn with that change selected and in a new agent conversation. They SHALL run in the order the list shows them, except that a ticked change SHALL run after every ticked change it states it must start after. With none or one ticked, Apply SHALL act on the selected change as before. Planned and archived changes SHALL NOT offer a checkbox. On a screen 640 px wide or less, where a picker replaces the list, no checkbox is offered.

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

### Requirement: Actions are shortcuts with no required order
The Console SHALL offer Explore, Design, Apply and Archive buttons, each sending the matching OpenSpec skill to the agent, keep them in one row in that order with the one fitting the phase highlighted, and SHALL NOT require any earlier step. Design SHALL send the propose skill, naming the selected change if there is one. A button with nothing to act on (no change selected for Apply or Archive, or an archived change) SHALL be disabled and say why.

#### Scenario: Apply a change
- **WHEN** the user clicks Apply on a selected change
- **THEN** the agent is asked to apply that change

#### Scenario: Any order
- **WHEN** the user applies a change that was never approved
- **THEN** the agent starts

#### Scenario: Archived change
- **WHEN** the selected change is archived
- **THEN** Design, Apply and Archive are disabled and Explore works

### Requirement: Document actions sit above the document
The Console SHALL show Request change and Approve for a document as links above its text.

#### Scenario: Long document
- **WHEN** a document is longer than the screen
- **THEN** both links are visible without scrolling to its end

#### Scenario: Request a change
- **WHEN** the user enters what should change and submits
- **THEN** the agent receives the change, the document and the comment

### Requirement: A brainstorm can be kept
The Console SHALL let the user save an exploration as a change's `explore.md`.

#### Scenario: Save
- **WHEN** the user names a change and saves the exploration
- **THEN** the agent creates the change if needed and writes `explore.md`, and the page shows it

### Requirement: The agent waits for decisions it asks for
When the agent needs a decision from the user, the system SHALL record it as pending and the agent SHALL NOT continue that work until the user resolves it. The agent SHALL NOT resolve a decision on the user's behalf.

#### Scenario: Agent asks
- **WHEN** the agent asks the user a question during a turn
- **THEN** a pending entry is written, the question is shown in the chat and the agent waits

#### Scenario: Answered
- **WHEN** the user answers in the chat or the Decisions view
- **THEN** the entry records the answer and the agent continues

#### Scenario: Answered after a restart
- **WHEN** the engine restarted while a decision was pending and the user then answers
- **THEN** the answer is recorded and sent to the same conversation

#### Scenario: Permission prompt
- **WHEN** the agent asks to run a command
- **THEN** the answer is logged and no decisions entry is written

### Requirement: Decisions have their own view
The Console SHALL offer a Decisions view beside Milestones, Specs and Changes, listing pending decisions first, with the number pending shown on its link.

#### Scenario: Something is waiting
- **WHEN** a repo has pending decisions
- **THEN** the link shows how many, and picking one shows its question, options, an answer box and its change

#### Scenario: Written outside the Console
- **WHEN** an entry was added from a terminal
- **THEN** the view shows it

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

### Requirement: The chat knows the selected spec
When the user selects a spec in the Specs view, the Console SHALL show that spec's name in the chat header in place of "No change selected", SHALL NOT show a phase for it, and SHALL tell the agent with each message which spec is selected, its state and the changes that touch it. The conversation SHALL remain the one for the repo. The agent SHALL ask which change is meant when the request needs a change and several touch the spec.

#### Scenario: A published spec
- **WHEN** the user selects a published spec that no change touches
- **THEN** the chat header names the spec and the agent is told the spec and its state

#### Scenario: A spec several changes touch
- **WHEN** the user selects a spec that two changes modify and asks the agent to change it
- **THEN** the agent is told both changes and asks which one the request belongs to

#### Scenario: Leaving the Specs view
- **WHEN** the user switches to the Changes view or selects a change
- **THEN** the spec is no longer sent as context and the chat follows the selected change as before

#### Scenario: The conversation stays
- **WHEN** the user selects another spec
- **THEN** the repo's conversation continues and a running turn goes on
