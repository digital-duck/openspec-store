# Proposal

## Why

The Console cannot start without the store tool: it runs it to list repos and write roadmaps. Yet `pyproject.toml` does not declare it. Only the README says that `graph-store` is "required", and `graph-store` lives in a private repo that nobody else can install. `openspec-store` is now public (MIT) and has everything `graph-store` had, plus `publish`. The Console should depend on it, so installing the Console installs the command it runs, and it should run that command by default.

## What Changes

- `pyproject.toml` declares `openspec-store` as a dependency: a direct reference to the public repo's `openspec_store` folder until the package is on PyPI, then a version range.
- The default store command becomes `openspec-store`. When no command is configured the engine finds it on `PATH`, else beside the Python interpreter that runs the engine, so an engine started without the environment activated still finds the command the dependency installed.
- `OPENSPEC_UI_STORE_COMMAND` and the older `OPENSPEC_UI_GRAPH_STORE` still work; `graph-store` can be named explicitly for as long as it is installed.
- The message for a missing command says that `openspec-store` is a dependency of the Console and how to reinstall it.
- README: the quick start installs the Console alone (it brings the tool), the manual `graph-store` steps and the "required" note are removed, and the configuration table shows the new default.
- **BREAKING:** a machine that relied on the default `graph-store` now runs `openspec-store`. Installing the Console (or `pip install` of the dependency) provides it; `OPENSPEC_UI_STORE_COMMAND=graph-store` keeps the old one.

**Not changed:** the Console still runs the tool as a separate command, not as an imported library; the subcommands it calls; `OPENSPEC_UI_STORE_DIR`; the database.

**Out of scope:** dropping the `OPENSPEC_UI_GRAPH_STORE` fallback; publishing `openspec-store` to PyPI; the `graph-store` alias and the tool's own changes (they belong to the `openspec-store` store); importing the tool in-process.

**Checkpoints touched:** none are added, changed or removed.

## Capabilities

### New Capabilities

None.

### Modified Capabilities
- `roadmap-api`: the default store command is `openspec-store`, found beside the interpreter if not on `PATH`; the Console's package declares the tool as a dependency.

## Impact

- Code: `pyproject.toml` (a dependency), `config.py` (the default and how it is found), `roadmap.py` and `chat.py` (the missing-command text).
- Tests: settings cases for the new default and its lookup (on `PATH`, beside the interpreter, neither); a test that the package metadata names the dependency.
- Docs: README (quick start, configuration table, "Switching the store command").
- Depends on `switch-to-openspec-store` and `read-several-checkouts` being archived first: it changes a requirement they change.
- No database or schema change.
