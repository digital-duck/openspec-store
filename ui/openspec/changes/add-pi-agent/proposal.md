## Why

When Claude Code reaches its session limit, work in the Console stops, although Pi is installed and can run other models. The developer wants Pi as a backup, and as a way to compare open-weight models with Claude on the same OpenSpec work.

## What Changes

- A third way to run the agent, `pi`, beside `claude -p` and the Agent SDK, chosen on the Settings page or with `OPENSPEC_UI_RUNNER`.
- Pi's model is chosen separately from Claude's, from the models Pi can use.
- No per-use API key reaches Pi unless the developer names its provider in the settings file.
- **Adds points where the developer must answer:** in a Pi turn, shell commands, writes outside the repo and its store, writes to protected places and every other tool wait, although Pi on its own asks nothing. Questions from the agent wait too. Reading, and editing files in the repo and its store, run without asking. Claude turns are unchanged.
- A conversation can move between Claude and Pi. The agent taking over is given what was said since its last turn, and the conversation says so.
- Each turn's record names the agent and the model that ran it.

Out of scope:

- Switching to Pi by itself when Claude reaches a limit, and detecting the limit.
- momagrid as Pi's model server (it has no endpoint Pi speaks).
- Installing Pi, signing it in and configuring its models: the developer does this in a terminal.
- Pi's own extensions, MCP servers and project `.pi` resources in Console turns.
- A report or page comparing the agents, and cost in money.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `agent-runner`: Pi as a second agent, its permission rule, its sign-in and keys, the hand-over between agents, and the model in the turn record.
- `app-settings`: choosing Pi and its model.

## Impact

- New: `agent/pi_runner.py`, `agent/pi_gate.ts` (packaged with the wheel), one database migration.
- Changed: `chat.py`, `app_settings.py`, `api.py`, `db/models.py`, `ui/settings_page.py`, `README.md`, `docs/DEV/console-design.md` section 14.
- External: needs Pi 1.12 or newer on the engine's `PATH`. Pi is not a Python dependency and is not required unless chosen.
