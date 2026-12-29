## MODIFIED Requirements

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
