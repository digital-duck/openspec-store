# Tasks

## 1. Removal
- [x] 1.1 Add `locations.forget` and the removal plan with its refusals in `register.py` (unknown store, `openspec-store`, registered elsewhere, taken archive target, each changing nothing). Verify: tests for each refusal, and for `forget` on a present, an absent and a missing file.
- [x] 1.2 Apply the removal: unregister, move to `ARCHIVE/<date>-<id>/`, save the registry entry, update registry, README table and locations, as a function `publish` can also call. Verify: tests that every file (untracked too) is archived, other stores are unchanged, and the folder is registered again when the move fails.
- [x] 1.3 Restore the code repo's config. Verify: tests for pointer replaced, location missing, folder missing and pointer to another store.
- [x] 1.4 Add `--remove` to `register` with optional `REPO`, argument checks, `--dry-run` and next-step output. Verify: CLI tests for each conflicting-argument case and for dry run changing nothing, and that the existing register tests still pass.
- [x] 1.5 Make `publish` call the shared archive and registry-removal code instead of its own copy. Verify: the publish tests pass unchanged, and no archive code is left in `publish.py`.

## 2. Search freshness
- [x] 2.1 Save the built store list beside the graph and include it in `is_stale`. Verify: tests in `test_build.py` for a removed and an added store, and that `ARCHIVE/` is not read.

## 3. Documentation and check
- [x] 3.1 Document removal, manual restore and the other-machine step in both READMEs and `skills/openspec-store/SKILL.md`. Verify: the documented `--dry-run` command runs.
- [x] 3.2 Run the whole test suite and `openspec validate add-register-remove --strict`. Verify: both pass.
- [x] 3.3 Remove `notes` with the new command, check it, then put it back. Verify: the archive holds every file, the code repo's config has no `store:` line, and after restoring both checkouts and the registration match what they were.
