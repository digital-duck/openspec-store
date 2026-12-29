# Design

## Context

See proposal.md. The Console already ran one external command through `RoadmapTool`, chosen by `OPENSPEC_UI_GRAPH_STORE`. It calls `locations --json` (the repo picker and code folders) and `roadmap --repo=X` (roadmaps). The command reads code folders from a checkout (`repo.locations.yaml`) that it finds as the parent of the store registered under its own id; `--store DIR` overrides that on `locations`, `register` and `registry`. `roadmap` does not need a checkout: it resolves repos through OpenSpec's global store registry. Measured with the installed command: the real checkout gives 19 of 20 repos with a code folder, an empty one 1 of 20.

## Goals / Non-Goals

**Goals:** switch command and checkout by environment alone; nothing changes when they are unset; a wrong checkout is visible.

**Non-Goals:** the default command (stays `graph-store`), any change to the tool, choosing the command on a page, new subcommands.

## Decisions

1. **Two settings, not auto-detection.** `OPENSPEC_UI_STORE_COMMAND` and `OPENSPEC_UI_STORE_DIR`. Alternative, use `openspec-store` when it is on `PATH`, was rejected: with both installed it would silently pick the one whose own store sits in a different checkout, and the picker would lose code folders. A switch is a deliberate act.
2. **The old name is a fallback for the command only.** `OPENSPEC_UI_GRAPH_STORE` is read when the new variable is unset or blank; the new one wins. Cost of keeping it is one line; shell profiles keep working. It can be dropped later.
3. **The checkout is passed as `--store`, on `locations` only.** That is the one call that needs it, and the option exists in the installed tool today, so no tool change is required. A checkout that is not a folder is refused before running anything, with the setting's name, because the tool's own error would not say where the value came from.
4. **The name in messages comes from the engine.** `RoadmapTool.name` is the file name of the configured command. Engine messages use it directly. The pages get it from `GET /roadmap/tool`, which starts no process, and fall back to `graph-store` if the engine cannot be asked. Streamlit holds no rule, and a React page would call the same route.
5. **Version only on the Settings payload.** `--version` costs a process, so `/roadmap/tool` omits it and `/settings` adds it (5 second limit; a failure shows a dash). Alternative, caching it, was rejected as more state for a page opened rarely.
6. **Read-only on the page.** The Settings page accepts no program paths or addresses, so the command and checkout stay in the environment and the page only shows them.
7. **State.** Both settings are environment variables read at start, like the bind address; a restart applies a change. Nothing is stored in the database or in the settings file.

## Risks / Trade-offs

- [Wrong checkout, code folders silently missing] -> The Settings page shows the checkout and the README says to set it when switching. No threshold warning: it would invent a rule about how many repos is normal.
- [An old shell profile still sets `OPENSPEC_UI_GRAPH_STORE`] -> It is honored, and the new variable overrides it.
- [A stub or renamed command whose file name is not the tool's name] -> Messages show the file name; set the variable to the real name or path.
- [Tool and Console versions drift] -> The version is shown; a version contract is a tool-side follow-up.

## Migration Plan

1. Install `openspec-store` in the engine's environment and register its own store with OpenSpec.
2. Export `OPENSPEC_UI_STORE_COMMAND=openspec-store` and `OPENSPEC_UI_STORE_DIR=<the checkout of the repo stores>`; restart the engine.
3. Check the Settings page and that repos still show code folders.

Rollback: unset both variables and restart. A later change flips the default once the public tool is published.
