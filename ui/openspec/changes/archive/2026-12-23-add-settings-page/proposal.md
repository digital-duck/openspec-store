# Proposal

## Why

How the Console runs the agent is set by environment variables read when the engine starts, and the model by whatever the engine's shell happens to hold (a retired `ANTHROPIC_MODEL` once made every turn fail). The developer wants to see and change this from the app.

## What Changes

- A third page, **Settings**.
- Choose `claude -p` or the Agent SDK, the model and the effort level. A choice applies from the next turn, without a restart.
- Set how many turns may run at once, 1 to 10.
- The page shows what is in force and where it comes from, the Claude Code sign-in, and which coding agents are installed. Only Claude Code can be selected.
- Choices are kept in a settings file the user may also edit.
- Each turn records the model it used, and the Chat Log shows it.

Out of scope: running any other agent; other providers, API keys and addresses; settings per repo; changing the engine's address, database or graph-store command. See explore.md for those later steps.

Checkpoints touched: none. Permission requests and questions wait for the user as before, and the page cannot change that.

## Capabilities

### New Capabilities
- `app-settings`: seeing and choosing how the app runs the agent.

### Modified Capabilities
- `agent-runner`: the runner can also be chosen in the app.
- `chat-log`: a turn shows the model used.

## Impact

`openspec-ui`: a settings module and two routes, model and effort passed by both runners, the UI client, a new page, tests and README. No database schema change, no new dependency. Follows `retire-gated-workflow`, which edits the same files, and `limit-parallel-turns`, which adds the limit on running turns.
