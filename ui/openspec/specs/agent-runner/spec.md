# agent-runner Specification

## Purpose

Runs OpenSpec and the coding agent headlessly against a target repository in an isolated workspace, and exposes the agent's activity as structured events, without tying the rest of the system to one agent.

## Requirements

### Requirement: Headless agent execution
The system SHALL run Claude Code without a terminal and expose its output as typed events (message, tool call, file edit, question, permission request, error, finished).

#### Scenario: Events are streamed
- **WHEN** the agent produces output during a turn
- **THEN** each item is exposed as a typed event in order, while the turn is still running

#### Scenario: Malformed output
- **WHEN** the agent emits output that cannot be parsed
- **THEN** the system records an error event with the raw text and does not crash

### Requirement: Single runner interface
The system SHALL reach the agent only through one runner interface so that the agent implementation can be replaced without changing the console or the log.

#### Scenario: Fake runner in tests
- **WHEN** the engine is configured with a scripted fake runner
- **THEN** chat, permissions and logging work without invoking Claude Code

### Requirement: The agent works in the repo and its store
The system SHALL run the agent in the repo's own folder, or in the change's worktree where the repo has them, with access to its OpenSpec store, using the user's own Claude Code skills, instructions and settings.

#### Scenario: Store outside the repo
- **WHEN** the repo points at a store
- **THEN** the agent reads and writes the change there

#### Scenario: Skills
- **WHEN** a skill command is sent
- **THEN** the skill runs as it does in the terminal

#### Scenario: Worktree
- **WHEN** a turn runs in a change's worktree
- **THEN** the agent reads and writes the change in the same store as every other change of the repo

### Requirement: Subscription sign-in is used
The system SHALL run the agent on the user's Claude Code sign-in and SHALL NOT switch to API-key billing on its own.

#### Scenario: API key in the environment
- **WHEN** an API key variable is set where the engine starts
- **THEN** it is not passed to the agent

#### Scenario: Not signed in
- **WHEN** Claude Code is not signed in
- **THEN** the user is told to sign in and no turn starts

### Requirement: The way the agent is run is configurable
The system SHALL run the agent through `claude -p` by default, or through the Claude Agent SDK when the user selects it in the app or configures it in the environment, a selection in the app taking precedence. The Console SHALL behave the same with either. The Agent SDK SHALL NOT be required unless the user selects it.

#### Scenario: Default
- **WHEN** no runner is configured and the Agent SDK is not installed
- **THEN** the Console works using `claude -p`

#### Scenario: Agent SDK selected but missing
- **WHEN** the Agent SDK is selected and not installed
- **THEN** no turn starts and the user is told what to install or set

#### Scenario: Unsupported by the selected runner
- **WHEN** the selected runner cannot provide a feature
- **THEN** the page says so and names the setting, instead of failing silently

### Requirement: Permission requests wait for the user
A tool call that the user's settings do not already allow SHALL wait for the user's answer, and SHALL NOT run without one, unless the user has turned on Accept All for that conversation. Accept All SHALL be off by default, SHALL end with the conversation or an engine restart, SHALL NOT answer the agent's questions, and each call it accepts SHALL be logged. It SHALL NOT answer a request that looks destructive, except routine cleanup of what a test run made, as the scenarios say.

#### Scenario: Deny
- **WHEN** the user denies a request
- **THEN** the tool does not run and the agent is told

#### Scenario: No bypass
- **WHEN** any session runs
- **THEN** permission checks are never switched off by the system on its own

#### Scenario: Accept All
- **WHEN** the user turns on Accept All while a request is waiting
- **THEN** that request and later ones run without asking, and questions still wait

#### Scenario: Destructive call with Accept All
- **WHEN** Accept All is on and the agent asks to run `rm` or an SQL delete
- **THEN** the call waits for the user and the prompt says why

#### Scenario: Scratch folder
- **WHEN** Accept All is on and the agent removes a path inside `/tmp` or a folder it made with `mktemp`
- **THEN** the call runs without asking

#### Scenario: Docker cleanup
- **WHEN** Accept All is on and the agent runs `docker rm -f test-db` or `docker network rm test-net`
- **THEN** the call runs without asking

#### Scenario: Docker data and bulk removal
- **WHEN** Accept All is on and the agent removes Docker volumes, uses `-v`, prunes, or removes by substitution such as `docker rm $(docker ps -aq)`
- **THEN** the call waits for the user

#### Scenario: Test leftovers in the working folder
- **WHEN** Accept All is on and the agent runs `rm -rf .pytest_cache build` or `rm -rf src/pkg/__pycache__`
- **THEN** the call runs without asking

#### Scenario: Run by another command
- **WHEN** Accept All is on and the `rm` is run by another command, such as `git rm`, `docker exec db rm -rf build`, `ssh host rm -rf build` or `xargs rm -rf build`
- **THEN** the call waits for the user

#### Scenario: Outside the working folder
- **WHEN** Accept All is on and the agent removes an absolute path outside the scratch folders, a path with `..` or `~`, or a relative path after a `cd`
- **THEN** the call waits for the user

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

### Requirement: A turn can be stopped
The system SHALL let the user stop a running turn and keep what was logged.

#### Scenario: Stop
- **WHEN** the user clicks Stop
- **THEN** the agent stops and earlier messages remain

### Requirement: Only local use
The engine SHALL accept requests only from this machine. It SHALL listen on a loopback address only, and SHALL refuse to start when configured with any other.

#### Scenario: Foreign host name
- **WHEN** a request arrives with a host name that is not loopback
- **THEN** it is rejected

#### Scenario: Address open to others
- **WHEN** the engine is started with `OPENSPEC_UI_BIND_HOST` set to `0.0.0.0` or to an address of the network
- **THEN** it does not start, and the message names the variable and says to publish the pages through a private network instead

#### Scenario: Loopback addresses
- **WHEN** the variable is not set, or is `127.0.0.1`, `localhost` or `::1`
- **THEN** the engine starts

### Requirement: Running turns are limited
The system SHALL run at most a configured number of turns at once across all repos, 3 by default and at least 1. A turn waiting for an answer counts as running. A further turn SHALL be refused, not queued, and the refusal SHALL name the repos with running turns and say which are waiting for an answer.

#### Scenario: Over the limit
- **WHEN** as many turns as the limit are running and the user sends a message for another repo
- **THEN** no agent is started, nothing is logged as sent and the user is told which repos are busy

#### Scenario: A slot frees
- **WHEN** one of those turns ends or is stopped
- **THEN** a new turn can start

#### Scenario: Sent at the same moment
- **WHEN** two turns are sent together with one slot free
- **THEN** exactly one starts

### Requirement: One turn per code folder
The system SHALL NOT start a turn while another runs in the same code folder, or in a folder containing it or inside it, whatever repo name it was registered under.

#### Scenario: Two names for one folder
- **WHEN** a turn is running and the user sends a message to another repo entry for that folder
- **THEN** it is refused, naming the repo that is using the folder

### Requirement: Changes of a cloned repo run side by side
In a repo whose changes have their own worktrees, the system SHALL keep one conversation per change and one for work with no change selected. It SHALL run at most one turn at a time in each, and turns of different ones at the same time, within the limit on running turns. Accept All, Stop and a new conversation SHALL apply to that one conversation only.

#### Scenario: Two changes at once
- **WHEN** a turn runs for `add-foo` and the user sends a message for `add-bar`
- **THEN** both run, each in its own folder

#### Scenario: Same change
- **WHEN** a turn runs or waits for an answer in `add-foo` and another message is sent for `add-foo`
- **THEN** it is refused, naming `add-foo`

#### Scenario: Accept All
- **WHEN** Accept All is turned on in the conversation of `add-foo`
- **THEN** requests in the conversation of `add-bar` still wait

#### Scenario: Restart
- **WHEN** the engine restarts and the user sends a message for `add-foo`
- **THEN** the agent continues the conversation of `add-foo`

### Requirement: One archive at a time
The system SHALL NOT start an Archive while another Archive of the same OpenSpec root is running, because both write the main specs.

#### Scenario: Second archive
- **WHEN** `add-foo` is being archived and the user clicks Archive on `add-bar`
- **THEN** it is refused, naming `add-foo`
