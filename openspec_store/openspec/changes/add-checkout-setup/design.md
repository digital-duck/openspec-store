# Design

## Context

See `proposal.md` for the motivation. A checkout is a git repo that is not itself an OpenSpec root; each child folder with an `openspec/` folder is one store. OpenSpec's own list of registered stores is per machine.

## Goals / Non-Goals

**Goals:**
- The Console can run every step without a terminal: no prompts, and JSON to read.
- Running a step again is safe.

**Non-Goals:**
- Managing git beyond the first commit, one remote and a plain push.

## Decisions

**1. Three small commands rather than options on `register`.** `register` is about one code repo; these are about the folder that holds the stores.

**2. `setup` refuses a folder that has anything in it.** An existing checkout is for `connect`. If the first commit fails, for example because git has no user name, the folder is kept and the reason is reported, since everything else is usable.

**3. `connect` never changes a registration.** An id that OpenSpec already lists at another folder is reported as skipped with that folder. A store's id comes from its `store.yaml`, else the registry entry for that folder, else the folder name with `_` as `-`. `ARCHIVE/` is not searched.

**4. The tooling's own store is registered only when named, or when all stores are connected.** Being registered makes its checkout the default target of `register`, which is wrong for someone who only wants examples. The Console therefore connects examples by name.

**5. `backup` without options only reads.** "Backed up" means: a remote, no uncommitted files, and no commit the remote-tracking branch lacks. It does not fetch, so it is quick and works offline. `--push` commits what is uncommitted, listing it first, then pushes the current branch. Alternative: push only what is committed. Rejected, because `register` commits nothing, so a new user would be told the store is backed up when it is not.

**6. Visibility is asked of `gh`, with `visibility.py` as it is.** Private passes. Public and unknown both stop a push unless `--allow-public` is given, because a wrong push cannot be taken back.

**7. URLs with credentials are refused by the new commands.** They would be visible in the process list and in the Console's job output.

### Where state lives

| State | Place |
|---|---|
| The stores, registry, README | files in the checkout, in git |
| Code locations | `repo.locations.yaml` in the checkout, ignored by git |
| Registered stores | OpenSpec's own machine-wide list |
| Remote | the checkout's git configuration |

## Risks / Trade-offs

- [`--push` commits another session's unfinished files] → The files are listed by the read-only call, and nothing is pushed without the option.
- [`gh` is missing or signed out, so every push stops] → The message says so and names `--allow-public`.
- [The remote already has commits] → The push is refused by git and its message is shown. Nothing is forced.
