## Context

Runners implement `ChatRunner` (`agent/base.py`): a turn yields typed events and asks through a callback that returns only when the user answered. `ChatService` handles Accept All, the destructive-call check, questions and logging above that interface, using Claude's tool names (`Bash`, `Edit`, `Write`, `file_path`).

Pi 1.12.0, as found on 2026-12-27:

- `--mode rpc` takes JSON commands on stdin and writes events on stdout. Extension dialogs travel the same way and block until answered.
- It has no permission prompts. An extension's `tool_call` handler can block a call, and a handler that throws blocks it too.
- A missing or broken `-e` extension stops the start with an error.
- It already finds the OpenSpec skills in `~/.agents/skills`, as `/skill:<name>`. It did not find `graph-store`, which is only in `~/.claude/skills`.
- Its docs list no Claude plan sign-in.
- `--session <id>` for an unknown session fails with `No session found matching`.

## Goals / Non-Goals

**Goals:** one more runner behind the same interface; the Console's gate applies to Pi; a switch in the middle of a change loses as little as possible.

**Non-Goals:** see the proposal. Also no sandbox: the permission rule is a gate for the developer, not isolation, exactly as for Claude.

## Decisions

**RPC subprocess, not the SDK.** `pi_runner.py` starts `pi --mode rpc --no-extensions --no-mcp --no-approve -e <pi_gate.ts>`, in its own process group, and splits stdout on LF only. The SDK is Node only and would add a second bridge process.

**The extension asks about everything, Python decides.** `pi_gate.ts` lets `read`, `grep`, `find`, `ls` and its own question tool through, and sends every other call to the runner as an `input` dialog without timeout, carrying JSON. Anything but an explicit allow blocks. The runner maps names and fields to the ones `ChatService` knows, allows `Edit` and `Write` inside the code folder and `add_dirs` itself (real paths; a path with `~`, a leading `@` or one that cannot be resolved asks), and passes the rest to `ask`. The rule then lives in one place and is tested with pytest. Alternative: policy in TypeScript, rejected for a second test stack.

**The check proves itself.** The extension registers a command `openspec-console-gate`. The runner asks for `get_commands` and sends the prompt only when it is there.

**Questions.** The extension registers a tool `AskUserQuestion` with the same input shape, so the system prompt and the skills work unchanged.

**Skills.** The runner passes `--skill` for each skill in `~/.claude/skills` and the repo's `.claude/skills` that Pi does not already list, and rewrites a leading `/name` to `/skill:name` when `get_commands` has it. `CLAUDE.md` in the repo is read by Pi itself; `~/.claude/CLAUDE.md` is not passed on.

**Keys.** Pi's environment is the engine's without `*_API_KEY`, `*_AUTH_TOKEN`, `*_OAUTH_TOKEN` and AWS credentials. `pi_key_providers:` in the settings file gives back the variables of named providers, never Anthropic's OAuth or auth token. Sign-ins and keys the developer saved in Pi (`auth.json`, `models.json`) apply, since that was their own choice. Alternative: pass everything, rejected because a shell full of keys would bill without anyone choosing it.

**Readiness.** `ChatService` asks the runner's own check. For Pi it is a non-empty `pi --list-models` in the environment above, and for a chosen model that its provider is among them; Pi judges the rest. The Claude sign-in is not checked for a Pi turn.

**Sessions and hand-over.** State lives in the database: `chat_session` gets a JSON column `agent_sessions` mapping agent to `{id, seq}`, where `seq` is the last event that agent has seen; the SDK and CLI runners share the key `claude`. The migration copies `agent_session_id` into it and keeps the old column. The hand-over is built from `chat_event` rows after that `seq`: user messages, agent messages, files edited and commands run, without tool output, newest kept up to 20,000 characters. It goes before the message (after it when the message is a command, which must stay first), marked as a record and not as instructions, and a `warning` event says it was sent. Pi resumes with `--session`; a first turn takes the id from `get_state`.

**Turn record.** `chat_turn` gets nullable string columns `agent` (`claude`, `pi`, later others), `agent_version`, `provider` and `model` in the same migration; `runner` stays as the way the agent was run (`cli`, `sdk`, `pi`). No enum and no lookup table: names are stored as reported, and `agent_sessions` is keyed by any agent id, so another CLI agent needs a runner but no migration. Existing turns get `agent` = `claude` and `provider` = `anthropic`. Portable types only. Alternative: tables of agents, providers and models, rejected: nothing reads them and every new model would need a row.

**Settings.** `runner: pi`, `pi_model`, `pi_models:` and `pi_key_providers:` live in the settings file, the last two edited by hand. `effort` maps one to one to `--thinking`. Streamlit only renders the choices the engine sends.

## Risks / Trade-offs

- [A switch sends the conversation to another model provider] → the notice names the model; with Ollama it stays on the machine.
- [Reading runs freely, so a remote model can be sent any file the user can read] → as for Claude Code inside the repo, but wider here. Recorded in the docs.
- [Free edits can change code that a later allowed command runs] → commands still ask; protected places ask.
- [A command that needs an API key fails in a Pi turn] → name the provider, or run it in a terminal.
- [Small local models follow skills poorly] → expected; the evaluation task records it. Hosted open-weight models need a named provider or a Pi sign-in.
- [Pi's RPC records change between versions] → the fake in the tests follows 1.12.0; one opted-in test drives the real Pi.

## Migration Plan

`openspec-console migrate` adds the columns. Nothing changes until `pi` is selected. To go back, select `claude -p`; the new columns are ignored.
