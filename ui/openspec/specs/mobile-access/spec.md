# mobile-access Specification

## Purpose

Lets the developer use the Console from a phone, away from the desktop, to see and answer what the agent waits for and to read and review OpenSpec documents. A narrow screen is one 640 px wide or less.

## Requirements

### Requirement: A waiting request is visible on a narrow screen
On a narrow screen the Console page SHALL show in its main area, without the chat being opened, that a permission request or question waits, for the shown conversation and for other changes of the repo.

#### Scenario: Request in the shown conversation
- **WHEN** a permission request or question waits in the shown conversation and the chat is closed
- **THEN** the main area says that the agent waits for an answer and that it is given in the chat

#### Scenario: Request of another change
- **WHEN** another change of the repo waits for an answer
- **THEN** the main area names that change with a link to its conversation

#### Scenario: Request that arrives during a turn
- **WHEN** a turn is running, the page is open and the agent asks
- **THEN** the notice appears within a few seconds without a tap

#### Scenario: Nothing waits
- **WHEN** nothing waits
- **THEN** no notice is shown

### Requirement: Waiting requests can be answered from a phone
On a narrow screen the chat SHALL use the screen's width when open, and SHALL show a waiting request's command or input in full, wrapped, with its answers as separate buttons.

#### Scenario: Long command
- **WHEN** a permission request holds a command longer than the screen is wide
- **THEN** the whole command is readable without being cut off, above the answer buttons

#### Scenario: Answer from the phone
- **WHEN** the user answers a request or question on the phone
- **THEN** it is recorded and the turn goes on, as from the desktop

#### Scenario: Back after leaving the browser
- **WHEN** the user switches away or locks the phone and later reloads the same address
- **THEN** the same repo and change are shown, with any request that still waits

### Requirement: Documents and decisions are read and reviewed on a narrow screen
On a narrow screen the Specs, Changes and Decisions views SHALL offer a picker of their entries in place of the list, with the picked entry's content below it at full width. Approve, Sign off and Request change SHALL remain available.

#### Scenario: Pick a change
- **WHEN** the user picks another change in the picker
- **THEN** its documents are shown, the address names it and the chat is about it

#### Scenario: Open a link
- **WHEN** the user opens a link to a change, from the board or a bookmark
- **THEN** the picker shows that change and its documents are below

#### Scenario: Wide content
- **WHEN** a document holds a table or code block wider than the screen
- **THEN** that block scrolls sideways and the rest of the page does not

#### Scenario: Wide screen
- **WHEN** the screen is wider than 640 px
- **THEN** the list is shown beside the content as before, with no picker and no waiting notice in the main area
