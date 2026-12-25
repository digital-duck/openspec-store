# Design

## Context

See proposal.md for why. Facts that shape the approach:

- A checkout is a git repo with one folder per store, a `store.registry.yaml` (one row per store, source of the README table) and a git-ignored `repo.locations.yaml` (store id to code folder, per machine).
- `openspec store register --id X` is **global per machine**: an id points at one path. A store cannot be live in two checkouts at once, so a copy would leave a dead duplicate and the move is the natural operation.
- `registry` and `locations` already read and write the registry and the locations file, and `register` shows how a checkout is found. The archive step is new here: the private `graph-store` tool has `register --remove`, which moves a store to `ARCHIVE/<date>-<id>/` with a `registry-entry.yaml`, but this package does not, and that command also restores the code repo's local config, which a publish must not do. `publish` writes the same archive layout itself.
- The private checkout holds stores for public and private code repos. The registry entry's `url` is the only link from a store to its code repo's visibility.

## Goals / Non-Goals

**Goals:**
- One command that moves a store safely, reusing the existing register, registry and locations code.
- Gates that catch the leaks a hand-made move would miss (private repo, secrets, home paths, personal emails, references to private repos).
- Both checkouts end in a consistent, committed state, or neither changes.

**Non-Goals:**
- Publishing in the other direction (`unpublish`), or copying a store while keeping the source live.
- Carrying git history over.
- Editing the code repo (its `store:` line stays) or pushing anything.
- Redacting findings automatically; the user fixes the files and runs again.

## Decisions

**1. Move, not copy.** The registration is global per machine, so a copy leaves two folders and one live id, which invites edits to the dead one. Alternative: copy and keep both registered under different ids. Rejected: it changes the id, breaking every `store:` pointer.

**2. Fresh history.** The target gets one commit. Old private-era commits can mention private things, and a path-filtered history extract would need a history rewrite tool and a second audit over every past revision. The source keeps the full history, and the archived copy keeps the final files. Alternative: `--with-history` via path filtering; deferred until someone needs it.

**3. `decisions.yaml` is published, and scanned like everything else.** The file is the record of the owner's approvals and belongs with the store's specs. The audit is what protects it, not an exclusion rule.

**4. Gate order: refusals, visibility, audit.** Cheap local checks first, then one `gh repo view <url> --json visibility`, then the file scan. All gates run and report together, so one run lists everything to fix. `--force` skips the visibility check and lets findings through, but nothing is silent: the output and both commit messages say it was forced. Alternative: a separate `--allow <kind>` per gate; more flags than the one-person use warrants.

**5. Audit is plain pattern matching over text files, with a short fixed list.** Credential patterns, `/home/<name>/` and `/Users/<name>/`, emails not matching `noreply`/`example`, and the urls and ids of other stores whose repos are not public. The list of private repos is computed from the source registry plus the same visibility lookup, cached for the run. Alternative: a dedicated secrets scanner. It would add a dependency and still know nothing about private repos.

**6. Steps and undo.** Order:

```
 gates -> copy folder to target -> move locations entry
       -> openspec store unregister + register at target
       -> archive source folder (move to ARCHIVE/) -> registry rows
       -> regenerate both README tables -> commit target -> commit source
```

Each step records an undo (remove the copy, restore the locations entry, re-register at the source path, move the archive back, restore the registry files from memory). On failure the undo list runs in reverse. Commits come last so that a failure before them leaves only working-tree changes to restore; a commit failure resets the commits it made (`git reset --soft HEAD~1`, then the same file restores).

**7. Commit only touched paths.** `git add -- <paths>` and `git commit -- <paths>`, so a source checkout with other uncommitted work (the usual state) keeps it. Subjects follow the store rule `<id>: <what>`: `<id>: publish: move the store from <source name>` and `<id>: publish: move the store to <target name>`.

**8. Refuse a dirty source store.** Uncommitted edits would be copied but not be in the source's history, so the archived copy and the committed history would disagree. The check is `git status --porcelain -- <id>/` in the source.

**9. The source registry row is removed, not tombstoned.** This matches the private `register --remove`, and the existing `registry`, `locations` and `ui` code assume every row has a folder. The archived `registry-entry.yaml` gains `published_to: <target name>` and the date, so the trail is not lost. Alternative: a `published` status row without a folder; it would need every reader to handle a missing folder.

**10. Default checkouts.** Source: where `openspec store list` places `<id>`, taking the parent of the store folder. Target: the parent of the registered `openspec-store` tooling store, found the same way `status` finds it. Both can be overridden (`--from`, `--to`) and must be git checkouts with a registry file.

## Risks / Trade-offs

- [The audit misses something private (a name, a plan, a business detail)] → It finds patterns, not meaning. `--check` is meant to be read; the README says to skim the store before the first publish. Fresh history limits the exposure to current files.
- [`--force` publishes secrets] → It is a deliberate flag, printed loudly, and recorded in the commits. A secret finding is still listed.
- [A failed undo leaves a half-moved store] → The command prints the remaining steps, and every step is a plain file or registry operation a person can finish by hand.
- [`gh` is missing or not signed in] → The visibility check fails closed with a message; `--force` is the way around, and the output says so.
- [Dropping the demo stores breaks someone's clone] → They were copies of private content, and the content is still available in the private checkout. The proposal marks it BREAKING.

## Migration Plan

1. Land the `publish` command and its tests.
2. Remove the four demo stores from this repo (they are untouched copies or stale snapshots), update the README, run `openspec-store registry --check`.
3. Run `publish --check` on each public repo's store in the private checkout, fix what it reports, then publish them one at a time. `zinet` is a good first run because its demo copy was identical.
4. Rollback for a single publish is the undo above; after commits, `git revert` in both checkouts plus `openspec store register <id>` at the old path.
