# Proposal

## Why

The tooling now lives in the public `openspec-store` package, but the private `graph-store` checkout still carries its own `graph_store/` copy, and its `graph-store` command, `graph_store` package and `graph-store` Claude Code skill are in use on the owner's machines and in `openspec-ui` (which calls `graph-store` by default). Two copies of the code will drift. The old name has to keep working long enough to move its callers, then go away, with a clear message in between.

## What Changes

- Add a `graph-store` console command to the `openspec-store` package that runs the same CLI as `openspec-store` with the same arguments, output and exit code, and prints a one-line deprecation notice to **stderr**.
- `openspec-store status` reports an installed old `graph-store` package and an old `graph-store` skill in the Claude skills folder, with the one command that removes each. Nothing is removed automatically.
- `install-skill` installs only the `openspec-store` skill; it does not touch a `graph-store` skill.
- README: a "Migrating from graph-store" section (uninstall the old package, install this one, move the skill, point `OPENSPEC_UI_STORE_COMMAND` at the new name, or leave it on `graph-store` until the UI changes).

## Capabilities

### New Capabilities
- `graph-store-alias`: the deprecated `graph-store` command and the migration hints that `status` gives.

### Modified Capabilities

## Impact

- Code: `pyproject.toml` (a second console script), `src/openspec_store/cli.py` (an alias entry point, extra `status` lines), tests.
- Docs: README migration section.
- Callers: `openspec-ui` keeps working through the alias, since its parsing reads stdout only.
- Out of scope, done in the `graph-store` store: deleting `graph_store/` from the private checkout and moving the skill link. Also out of scope: removing the alias (a later change, once nothing calls it), and the UI's own switch to `openspec-store`.
