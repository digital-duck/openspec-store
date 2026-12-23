# Design

## Context

`store.registry.yaml` is committed and feeds the README table; it already has `url` (the web address). Code repos carry only `store: <id>`.

## Goals / Non-Goals

**Goals:** a reliable store-to-code mapping that costs one command per repo.

**Non-Goals:** managing clones after creating them.

## Decisions

**Paths go in `<checkout>/repo.locations.yaml`, ignored by git.** Paths differ per machine and the registry and README are published. Alternatives: a `path` field in the registry (leaks and conflicts across machines); scanning folders for `store:` lines (slow, ambiguous with worktrees and copies).

**State:** the locations file is the only new state; everything else stays in the registry and the repos.

**The tooling store** (`openspec-store` itself) needs no entry: its code is the store folder.

**Clones go to `OPENSPEC_UI_WORKTREE_DIR`** (default `~/openspec/worktree`), the setting openspec-ui uses for working copies, so one setting covers both tools. The default is visible so that VS Code can work with the clones. It sits beside the checkouts under `~/openspec`, inside none of them. `~` is expanded and the folder is created if missing.

**Clone before register.** A failed clone leaves no registry or store change. Cloning uses the user's own git setup.

## Risks / Trade-offs

- [A moved repo leaves a stale path] -> listed as missing; registering again replaces it.
- [Cloning a URL runs on the user's machine] -> clone only; nothing from the repo is executed.
