# Spec Delta

## Purpose

Shows the open changes of every registered repo on one board, by how far each has come, so the developer can see what needs attention and open it in the Console.

## ADDED Requirements

### Requirement: Changes are shown by stage
The board SHALL show each open change of every registered repo in one of four columns, by its tasks: Planning (no tasks), Ready to apply (none ticked), In progress (some ticked) and Complete (all ticked). Each column SHALL show its number of changes.

#### Scenario: No tasks yet
- **WHEN** a change has no `tasks.md`, or one without a task
- **THEN** it is in Planning

#### Scenario: Nothing ticked
- **WHEN** a change has 6 tasks and none is ticked
- **THEN** it is in Ready to apply

#### Scenario: Some ticked
- **WHEN** 4 of a change's 11 tasks are ticked
- **THEN** it is in In progress

#### Scenario: All ticked
- **WHEN** all of a change's tasks are ticked and it is not archived
- **THEN** it is in Complete

#### Scenario: Planned only
- **WHEN** a change is named in `milestones.yaml` but has not been created
- **THEN** it is not on the board

### Requirement: A card sums up its change
A card SHALL show the repo, the change name, the start of the proposal's "Why" as plain text when there is one, and the ticked and total tasks when there are tasks.

#### Scenario: Change with a proposal and tasks
- **WHEN** a change has a proposal with a "Why" section and 5 of 8 tasks ticked
- **THEN** its card shows the start of that text and 5/8 tasks

#### Scenario: No proposal
- **WHEN** a change has no proposal
- **THEN** its card shows no summary and no error

#### Scenario: Markup in a proposal
- **WHEN** the "Why" text holds HTML or markdown
- **THEN** the card shows it as text and nothing in it takes effect

### Requirement: A change in Planning shows what to write next
A card in Planning SHALL show the artifacts of the change's workflow as written, skipped, next or waiting, as the `openspec` command reports them.

#### Scenario: New change
- **WHEN** a change of the default workflow has no artifact yet
- **THEN** its card shows Proposal as next and Specs, Design and Tasks as waiting

#### Scenario: The command cannot say
- **WHEN** the `openspec` command is missing or fails for a change
- **THEN** the card is shown without the artifacts, and the rest of the board is unaffected

### Requirement: Cards show where the agent is
A card SHALL be marked while a turn of this engine runs for its change, and SHALL be marked differently while that turn waits for the developer's answer. A turn with no change selected SHALL be shown above the columns with its repo.

#### Scenario: Running
- **WHEN** the agent works on a change
- **THEN** its card says the agent is running

#### Scenario: Waiting
- **WHEN** the agent asked for a permission or put a question in that turn
- **THEN** the card says it waits for the developer's answer

#### Scenario: Turn ended
- **WHEN** the turn ends
- **THEN** the mark is gone at the board's next check

#### Scenario: No change selected
- **WHEN** a turn runs for a repo with no change selected
- **THEN** a line above the columns names the repo and links to it in the Console

### Requirement: The board shows the roadmap files, kept fresh
The board SHALL show what the repos' roadmap files say. Before showing them the engine SHALL refresh the roadmap file of each repo that has none or whose specs, changes or milestones changed since it was written, and SHALL leave the others untouched.

#### Scenario: Out of date
- **WHEN** a task was ticked by hand after the roadmap file was written and the board is opened
- **THEN** the roadmap file is refreshed and the card shows the new count

#### Scenario: Up to date
- **WHEN** nothing changed in a repo since its roadmap file was written
- **THEN** its file is not rewritten

#### Scenario: Change archived
- **WHEN** a change was moved to the archive outside the Console
- **THEN** it is gone from the four columns after the board's next check

#### Scenario: Console agrees
- **WHEN** a card is opened in the Console
- **THEN** the change is listed there with the same task count

### Requirement: An open board follows the work
While the board is open it SHALL check for changes at least every 15 seconds without a click, keeping the repo, search, sort and Archived choices.

#### Scenario: Agent ticks a task
- **WHEN** a task is ticked while the board is open
- **THEN** the card shows the new count, or moves to its new column, within 15 seconds and the choices made on the page stay

### Requirement: One repo's trouble does not hide the others
When a repo cannot be read or its roadmap cannot be refreshed, the board SHALL name the repo and the reason, SHALL show that repo's last roadmap when there is one, and SHALL show all other repos as usual.

#### Scenario: Invalid plan file
- **WHEN** a repo's `milestones.yaml` is invalid
- **THEN** the board names the repo with the reason, shows its cards from the last roadmap file, and shows every other repo

#### Scenario: Not tried again without a change
- **WHEN** a refresh failed and none of that repo's files changed
- **THEN** the next check does not run it again and still shows the reason

#### Scenario: Engine unreachable
- **WHEN** the engine cannot be reached
- **THEN** the page shows a clear error and does not crash

### Requirement: The board can be narrowed and ordered
The board SHALL offer one choice per repo that has changes on it, with its number, beside All; a search over change name, repo and summary; and sorting by name or by progress, either way. With several stores it SHALL also offer a store choice, whose repos are shown. The column numbers SHALL count the cards shown.

#### Scenario: Store choice at first
- **WHEN** the board opens and there are several stores
- **THEN** the store choice lists each store and All, with `openspec-store` first and picked when it is a store, otherwise All is picked; the repo choices and cards are those of the picked store

#### Scenario: Another store or All
- **WHEN** the user picks another store, or All
- **THEN** the repo choices, their numbers and the cards are those of that store, or of every store

#### Scenario: One store only
- **WHEN** there is only one store
- **THEN** no store choice is shown

#### Scenario: Clear
- **WHEN** the user presses Clear
- **THEN** the search is empty, the sort is the first one and the store is the one the board opens on; the repo choice and the Archived switch stay as they were

#### Scenario: One repo
- **WHEN** the user picks a repo
- **THEN** only its cards are shown and the column numbers follow

#### Scenario: Search
- **WHEN** the user searches for a word in a change's name, repo or summary, in any case
- **THEN** only matching cards are shown

#### Scenario: Nothing matches
- **WHEN** no change matches
- **THEN** the board says so instead of showing four empty columns

### Requirement: Archived changes are shown on request
The board SHALL offer an Archived switch, off at first, that lists the archived changes with their archive date, newest first and at most 30, and says how many there are in all.

#### Scenario: Switched on
- **WHEN** 110 changes are archived and the user turns Archived on
- **THEN** the 30 newest are listed and the page says 30 of 110 are shown

### Requirement: A card opens its change in the Console
A card's name SHALL open that change in the Console's Changes view, whichever repo the Console showed before.

#### Scenario: Another repo was open
- **WHEN** the Console last showed repo A and the user opens a card of repo B
- **THEN** the Console shows repo B with that change selected

### Requirement: The board is the first page
The page menu SHALL list OpenSpec, Console, Chat Log and Settings in that order at one level, and the board SHALL open first. An address without a page that names a repo SHALL open the Console with everything the address names.

#### Scenario: Plain address
- **WHEN** the user opens the app without a page or repo in the address
- **THEN** the board is shown

#### Scenario: Old Console bookmark
- **WHEN** the user opens `/?repo=ui&view=changes&item=add-x`
- **THEN** the Console shows change `add-x` of `ui`

#### Scenario: Back to the board
- **WHEN** the user picks OpenSpec in the menu while the Console shows a repo
- **THEN** the board is shown
