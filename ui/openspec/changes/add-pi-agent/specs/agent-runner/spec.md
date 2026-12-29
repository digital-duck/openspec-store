## ADDED Requirements

### Requirement: Pi's tool calls wait for the user
In a Pi turn the system SHALL let reading and searching run, and file writes and edits inside the code folder and its store. Every other tool call SHALL wait for the user's answer as a Claude turn's requests do, including Accept All and its destructive-call rule.

#### Scenario: Shell command
- **WHEN** Pi asks to run a shell command
- **THEN** it does not run until the user allows it

#### Scenario: Edit in the repo
- **WHEN** Pi edits a file inside the code folder or the store
- **THEN** it runs without asking and is logged as a file edit

#### Scenario: Write outside
- **WHEN** Pi writes a path that resolves outside the code folder and the store, also through a symbolic link or `..`
- **THEN** the call waits for the user

#### Scenario: Protected places
- **WHEN** Pi writes inside `.git`, `.pi` or `.claude`, or to `openspec/decisions.yaml`
- **THEN** the call waits for the user

#### Scenario: Destructive command with Accept All
- **WHEN** Accept All is on and Pi asks to run `rm` on a file of the repo
- **THEN** the call waits for the user and the prompt says why

#### Scenario: A question
- **WHEN** Pi's agent asks the user a question
- **THEN** it waits for the answer, also with Accept All on, and is recorded as a decision

### Requirement: No Pi turn runs without the permission check
The system SHALL start no Pi turn unless its permission check is loaded in that run, and SHALL NOT load extensions, MCP servers or project-local Pi resources that could run tools around it.

#### Scenario: Check missing
- **WHEN** the permission check cannot be loaded
- **THEN** no prompt is sent to the model and the user is told why

#### Scenario: Repo with its own extension
- **WHEN** the repo holds a `.pi/extensions` folder
- **THEN** it is not loaded

### Requirement: A conversation can move between agents
The system SHALL keep the session of each agent in a conversation. When the agent for a message missed turns of that conversation, the system SHALL send it what the user and the other agent said and did since its last turn, limited in size with the newest kept, and SHALL say in the conversation that it did so.

#### Scenario: Claude to Pi
- **WHEN** the user switches to Pi and sends a message in a conversation held with Claude
- **THEN** Pi receives the earlier messages with the new one, and the conversation shows the hand-over

#### Scenario: Back to Claude
- **WHEN** the user switches back to Claude
- **THEN** Claude's earlier session is resumed and it receives the turns made with Pi

#### Scenario: Too long
- **WHEN** the missed turns exceed the limit
- **THEN** the oldest are left out and the hand-over says so

### Requirement: Turns can be compared
The system SHALL record for each turn which agent ran it and how, the agent's version, the model provider and model, and the token counts it reported. These SHALL be kept as reported or chosen, not limited to a list the system knows, so that another agent, provider or model needs no change of the database.

#### Scenario: A Pi turn
- **WHEN** a Pi turn ends
- **THEN** its record names `pi` and its version, the provider and model, and the token counts

#### Scenario: A Claude turn
- **WHEN** a turn of `claude -p` or of the Agent SDK ends
- **THEN** its record names the agent `claude`, which of the two ran it, the provider `anthropic` and the model

#### Scenario: Unknown names
- **WHEN** an agent the system has not heard of reports a new provider and model
- **THEN** they are stored as they are

#### Scenario: Nothing reported
- **WHEN** an agent reports no model or counts
- **THEN** they are left empty

## MODIFIED Requirements

### Requirement: The agent works in the repo and its store
The system SHALL run the agent in the repo's own folder, or in the change's worktree where the repo has them, with access to its OpenSpec store. Claude Code SHALL use the user's own Claude Code skills, instructions and settings. Pi SHALL use the repo's instruction files and the user's and repo's skills.

#### Scenario: Store outside the repo
- **WHEN** the repo points at a store
- **THEN** the agent reads and writes the change there

#### Scenario: Skills
- **WHEN** a skill command is sent
- **THEN** the skill runs as it does in the terminal

#### Scenario: Skill command with Pi
- **WHEN** `/openspec-explore` is sent in a Pi turn and Pi can load that skill
- **THEN** Pi runs that skill

#### Scenario: Worktree
- **WHEN** a turn runs in a change's worktree
- **THEN** the agent reads and writes the change in the same store as every other change of the repo

### Requirement: Subscription sign-in is used
The system SHALL run Claude Code on the user's Claude Code sign-in, and SHALL NOT switch any agent to API-key billing on its own. A Pi turn SHALL get an API key from the environment only for a provider the user named in the settings file.

#### Scenario: API key in the environment
- **WHEN** an API key variable is set where the engine starts
- **THEN** it is not passed to the agent

#### Scenario: Provider named by the user
- **WHEN** the settings file names a provider for Pi and its key variable is set
- **THEN** Pi turns get that key and no other

#### Scenario: Not signed in
- **WHEN** the chosen agent is not ready to use the chosen model
- **THEN** the user is told what to do and no turn starts

#### Scenario: Claude at its limit
- **WHEN** Pi is chosen and Claude Code is signed out or at its limit
- **THEN** Pi turns still start

### Requirement: The way the agent is run is configurable
The system SHALL run the agent through `claude -p` by default, or through the Claude Agent SDK or Pi when the user selects it in the app or configures it in the environment, a selection in the app taking precedence. The Console SHALL behave the same with each, except as other requirements say. Neither the Agent SDK nor Pi SHALL be required unless the user selects it.

#### Scenario: Default
- **WHEN** no runner is configured and neither the Agent SDK nor Pi is installed
- **THEN** the Console works using `claude -p`

#### Scenario: Agent SDK selected but missing
- **WHEN** the Agent SDK is selected and not installed
- **THEN** no turn starts and the user is told what to install or set

#### Scenario: Pi selected but missing
- **WHEN** Pi is selected and not installed
- **THEN** no turn starts and the user is told what to install or set

#### Scenario: Unsupported by the selected runner
- **WHEN** the selected runner cannot provide a feature
- **THEN** the page says so and names the setting, instead of failing silently

### Requirement: A conversation continues
The system SHALL keep the agent session of each repo, or of each change where changes have their own worktrees, so later messages continue it, also after an engine restart, and SHALL let the user start a new one. When the agent no longer has that session, the message SHALL be sent in a new agent session of the same conversation, and the conversation SHALL say that the agent does not remember what came before.

#### Scenario: Restart
- **WHEN** the engine restarts and the user sends a message
- **THEN** the agent continues the same conversation

#### Scenario: One turn at a time
- **WHEN** a turn is running for a repo whose changes have no worktrees of their own
- **THEN** a second one is not started

#### Scenario: Agent session missing
- **WHEN** the user sends a message in a conversation whose agent session is not on this machine, as after a move to another one
- **THEN** the message is answered in a new agent session, the notice is shown and logged, and the next message continues the new session

#### Scenario: Another failure
- **WHEN** a turn fails for any other reason
- **THEN** the failure is shown, the message is not sent again and the agent session is kept

#### Scenario: New conversation
- **WHEN** the user starts a new conversation
- **THEN** no agent's earlier session or messages are carried into it
