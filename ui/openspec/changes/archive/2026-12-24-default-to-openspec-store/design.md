# Design

## Context

See proposal.md. `Settings.store_command` defaults to `graph-store`; the package declares `zinet` but not the store tool, which the README asks the developer to install by hand from a private repo. `openspec-store` is public and not yet on PyPI (its own dependency `zinet>=0.4.0` is not either). The Console runs the tool as a subprocess and reads stdout only.

## Goals / Non-Goals

**Goals:** installing the Console installs the tool; the default command is the tool the package depends on; old setups can still name `graph-store`.

**Non-Goals:** importing the tool as a library; PyPI publishing; removing the old variable.

## Decisions

1. **A direct reference for now.** `openspec-store @ git+https://github.com/digital-duck/openspec-store.git#subdirectory=openspec_store`. It installs with pip today, and it is replaced by a version range when the package is on PyPI (PyPI refuses direct references, so this matters only at that release). Alternatives: no declaration (the problem), or an optional extra (the Console does not start without the tool, so it is not optional).
2. **Keep the subprocess boundary.** A dependency makes sure the command exists; it does not make the engine import it. Keeping the command configurable, isolating its failures and timeouts from the engine, and keeping the same contract a React front end or another tool version would meet are worth more than saving a process. The package's `ui` extra stays out of the dependency: the Console needs `locations` and `roadmap`, not the search page.
3. **Find the default beside the interpreter too.** `shutil.which("openspec-store")` first, then `<dir of sys.executable>/openspec-store`. An engine started by an absolute path or a service unit, without the environment activated, would otherwise miss the command the dependency just installed. An explicit setting is used as written: no search, no surprise.
4. **The old variable stays.** `OPENSPEC_UI_GRAPH_STORE` is still read as a fallback; removing it is a later, separate change.
5. **`graph-store` keeps working by name.** Until the tool's own alias exists, `OPENSPEC_UI_STORE_COMMAND=graph-store` runs whatever `graph-store` is installed; this change does not touch it.

## Risks / Trade-offs

- [A machine with both tools installed picks a different one than before] -> The Settings page shows the command in force; the README's migration step names the variable to set.
- [The direct reference breaks if the repo moves or is renamed] -> It is replaced by a PyPI range at the first release; until then the install fails loudly and says why.
- [The tool and the Console drift] -> The Settings page already shows the version; a version floor is added to the dependency when the tool gains a contract worth requiring.

## Migration Plan

1. Archive `switch-to-openspec-store` and `read-several-checkouts`, then this change.
2. In the engine's environment: `pip install -e .` (reinstalls with the new dependency). Remove the manual `graph-store` install from any setup notes.
3. Restart the engine; the Settings page should show `openspec-store`.

Rollback: set `OPENSPEC_UI_STORE_COMMAND=graph-store`, or reinstall the previous version.
