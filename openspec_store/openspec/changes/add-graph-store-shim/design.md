# Design

## Context

See proposal.md for why. The package defines one console script, `openspec-store = openspec_store.cli:main` (a click group). The old distribution `graph-store` defines a script with the same name `graph-store`, so installing both into one environment makes pip overwrite one with the other. `openspec-ui` calls the command as a subprocess and reads standard output only (`--version` falls back to stderr only when stdout is empty); on failure it shows stderr, then stdout.

## Goals / Non-Goals

**Goals:**
- Callers of `graph-store` keep working unchanged while they move.
- A person running the old name learns the new one on every run.
- One implementation: the alias is a thin entry point, not a copy.

**Non-Goals:**
- Removing the alias, or setting a date for it.
- Cleaning up the private checkout or the user's skills folder automatically.
- Any change in how the CLI itself behaves.

## Decisions

**1. A second console script in the same package.** `graph-store = openspec_store.cli:graph_store_main`, which writes the notice to stderr and calls `main(prog_name="openspec-store")`. Alternatives: a separate `graph-store` distribution that depends on `openspec-store` (another package to publish and version), or a symlink (not portable, no notice).

**2. Notice on stderr, never stdout.** `openspec-ui` and any script parse stdout. The one visible effect is that the UI's error text includes the notice line when a call fails; accepted, because the UI is being switched separately.

**3. Usage shows `openspec-store`.** Passing `prog_name` makes `--help`, usage errors and `--version` read the same as the real command, so the notice and the help agree.

**4. `status` reports, never removes.** The old package and the old skill are the user's environment, and the old skill's folder is a symlink into the private checkout. `status` prints the exact command (`pip uninstall graph-store`, `rm ~/.claude/skills/graph-store`), the user runs it. The package check uses `importlib.metadata`; the skill check looks for the folder or link by name.

**5. `install-skill` ignores the old skill.** The two skills would both trigger on the same requests while both exist, but replacing the old one belongs to the migration step the user runs, not to a command that is asked only to install the new one.

## Risks / Trade-offs

- [Both distributions installed, scripts overwrite each other] → `status` reports the old package; the README migration steps say to uninstall it first.
- [The alias is never removed] → It is cheap (one entry point). Removal is its own later change once `status` shows nothing on the owner's machines and the UI has switched.
- [The notice is noisy in scripts that capture stderr] → One line per run; the alias is temporary.

## Migration Plan

1. Release `openspec-store` with the alias.
2. On each machine: `pip uninstall graph-store`, `pip install -e <openspec-store>/openspec_store`, remove the old skill link, `openspec-store install-skill`.
3. In the private checkout (a change in the `graph-store` store): remove `graph_store/` and its registration.
4. Switch `openspec-ui` to `openspec-store` (separate change in the `ui` store), then retire the alias in a later change.
