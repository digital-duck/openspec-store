# Proposal

## Why

The repo store tool is moving from the private `graph-store` to the public `openspec-store` (a new command name, a new checkout for its own store). openspec-ui runs that command to list repos and write roadmaps, and finds each repo's code folder through a checkout the command picks by its own store id. A plain switch of the command would keep every repo in the picker but lose 19 of 20 code folders, which turns the chat off without saying why. The Console should be switchable by configuration, ahead of the move, so the switch is a matter of two environment variables.

## What Changes

- Two settings choose the store tool: `OPENSPEC_UI_STORE_COMMAND` (the command; default `graph-store`) and `OPENSPEC_UI_STORE_DIR` (the checkout of repo stores it reads; unset by default). The older `OPENSPEC_UI_GRAPH_STORE` is read as the command when the new one is unset.
- When a checkout is set, the engine passes it to the command (`locations --json --store <dir>`). A checkout that is not a folder is refused with a message naming the setting.
- Error and hint texts name the configured command (for example "Run `openspec-store register <folder>`"), taken from the engine, not from the page.
- A read-only "Repo store" block on the Settings page shows the command, its version and the checkout in force.
- The engine offers `GET /roadmap/tool` (command, name, checkout) and the settings payload gains a `store` block with the version.
- README documents both settings and how to switch.

**Not changed:** with neither setting present, everything behaves as before: same command, same default checkout.

**Out of scope:** changing the default command to `openspec-store` (a later change, once it is published and the developer's machine is switched); the tool side (an `OPENSPEC_STORE_DIR` variable, a `graph-store` alias, a version contract), which belongs to the tooling's own store; choosing the command or checkout on the Settings page (it accepts no program paths); changing which subcommands the Console calls; the database.

**Checkpoints touched:** none are added, changed or removed.

## Capabilities

### New Capabilities

None.

### Modified Capabilities
- `roadmap-api`: the engine runs the configured store command and passes a configured checkout to it; it reports which are in force.
- `app-settings`: the Settings page shows the store command, its version and the checkout, read-only.

## Impact

- Code: `config.py` (two settings, the old name as a fallback), `roadmap.py` (`RoadmapTool` takes a checkout, reports its name and version), `api.py` (`/roadmap/tool`, `store` in `/settings`), `chat.py` and the Console, chat and Settings pages (hint texts), `ui/client.py`, `ui/shared.py`.
- Tests: the stub command records its arguments and answers `--version`; new cases for the settings, the alias, the checkout and the messages; the existing ones follow the renamed field `store_command`.
- Docs: README (configuration table, "Switching the store command").
- No database or schema change. The tool is not changed.
