# Spec Delta

## MODIFIED Requirements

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
