## Context

See proposal.md and explore.md. `make_runner` picks a runner from `Settings`, loaded once from the environment. Both runners start Claude Code, which takes `--model` and `--effort` (low to max); the Agent SDK has `model` and `effort` options. `agent_env` already drops API key variables but passes `ANTHROPIC_MODEL` through.

## Goals / Non-Goals

**Goals:** choose runner, model, effort and the turn limit from the app; show what is in force. **Non-Goals:** an agent or provider abstraction ahead of the second agent or provider.

## Decisions

- **State: a YAML file**, `~/openspec/openspec-ui.settings.yaml` (`OPENSPEC_UI_SETTINGS_FILE`), outside git, written atomically. Not the database: it is the user's configuration, hand-editable, and needs no migration. The log stays in the database.
- **Read at the start of each turn**, so no restart is needed and a running turn keeps what it started with.
- **Precedence: chosen in the app, then environment, then default.** "Default" removes the choice. An unset model or effort passes no option, leaving Claude Code to decide.
- **The turn limit** is one more setting, `max_turns`, with `OPENSPEC_UI_MAX_TURNS` and 3 behind it. `limit-parallel-turns` reads it when a turn is asked for. The ceiling of 10 bounds what a request to this unauthenticated engine can raise it to.
- **Models are Claude Code's aliases** (`opus`, `sonnet`, `haiku`, `fable`) plus a `models:` list in the file. Aliases follow new releases, so no model id is hard-coded.
- **Two routes**, `GET /settings` (values, sources, choices, agents) and `PUT /settings` (validated against those choices). All rules are in the engine, so another front end needs no logic.
- **A conversation continues across a runner or model change:** both runners resume Claude Code's own sessions. Verified in task 3.1; if resume fails, a runner change starts a new conversation instead.
- **The model recorded is the reported one**, taken from the agent's stream and stored in the `finished` event's data.
- **Agents are detected** by looking for their command on the engine's `PATH` and asking its version, with a short timeout.

## Risks / Trade-offs

- [An agent allowed to run `curl` changes the settings] -> only listed values can be set; nothing that redirects traffic, runs another program or relaxes permissions.
- [A chosen model is not available on the account] -> the turn's error is shown, naming where the model was chosen.
- [An alias in the file is wrong] -> same error path.

## Migration Plan

No data migration. Without a settings file the app behaves as before. Rollback is reverting the commits.
