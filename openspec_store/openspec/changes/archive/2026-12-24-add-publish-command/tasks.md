# Tasks

## 1. Drop the demo stores
- [x] 1.1 Remove `zinet/`, `app-graph/`, `graflang/` and `work-graph/` from the repo and their rows from `store.registry.yaml`; regenerate the README table with `openspec-store registry`. Verify: `openspec-store registry --check` exits 0 and `git ls-files` lists none of the four folders.
- [x] 1.2 Rewrite the README text that presents them as the worked example so it points at `publish` and at the stores published later. Verify: no README line names the four as shipped examples.
- [x] 1.3 Make tests that used the demo stores as fixtures build their own temporary stores; confirm `registry`, `locations`, `roadmap` and the search page work with a checkout that holds no stores besides the tooling. Verify: `pytest` passes with the four folders gone.

## 2. Audit
- [x] 2.1 Add the audit: scan a store folder's text files for credential patterns, home-folder paths, non-`noreply`/`example` emails and url or id of non-public stores, returning `file`, `line`, `kind`. Verify: unit tests with one file per kind, a clean store with none, and a binary file skipped.
- [x] 2.2 Add the visibility lookup through `gh repo view <url> --json visibility` with a result of public, not public or unknown (no url, no `gh`, lookup failed). Verify: tests with a fake `gh` on `PATH` for each of the three results, and a test that a run looks each repo up once.

## 3. Plan and gates
- [x] 3.1 Add the publish plan: resolve source and target checkouts, and run the refusal checks (unknown id, missing folder, target has the id, same checkout, dirty source store, target not a git checkout with a registry). Verify: one test per refusal, each asserting nothing changed in either checkout.
- [x] 3.2 Combine the refusals, visibility and audit into `--check`, all reported together, exit 1 on any failure, and `--force` handling that skips visibility and lets findings through while printing them. Verify: tests for pass, each failure, and forced output.
- [x] 3.3 Add `--dry-run` listing every step. Verify: a test that the listing names the copy, registration, archive, registry edits and both commits, and that a snapshot of both checkouts and the registration is identical afterwards.

## 4. Apply
- [x] 4.1 Copy the folder to the target, move the locations entry, and re-register the id at the target with `openspec store`. Verify: a test with temporary checkouts and a fake `openspec` shows the target path registered and the locations entry moved.
- [x] 4.2 Archive the source folder to `ARCHIVE/<date>-<id>/` with `registry-entry.yaml` (adding `published_to` and the date), remove the source registry row, add the target row, and regenerate both README tables. Verify: tests on the resulting trees and on both `registry --check` runs.
- [x] 4.3 Commit only the touched paths in the target and then the source, with the subjects from the spec (and a forced marker when `--force` was used), or stage only with `--no-commit`. Verify: tests that each checkout gains exactly one commit, that unrelated modified files stay modified, and that nothing is pushed.
- [x] 4.4 Record an undo for each step and run them in reverse on failure, including resetting a commit already made. Verify: failure-injection tests at registration, at the archive step and at each commit leave both checkouts and the registration as before, and a failed undo prints the remaining steps.

## 5. CLI and docs
- [x] 5.1 Wire `publish <id> [--from] [--to] [--check] [--dry-run] [--force] [--no-commit]` into the CLI and print a short summary and next steps (push both checkouts). Verify: `openspec-store publish --help` lists the options and a CliRunner test covers a full publish.
- [x] 5.2 Document `publish` in the README: what it moves, the gates, `--force`, fresh history, and the advice to skim the store before the first publish. Verify: the README section exists and its example commands match the options in `--help`.

## 6. Integration
- [x] 6.1 Run `publish zinet --check` and `--dry-run` against the real private checkout and the real public checkout. Verify: both exit as expected, and `git status` in both checkouts is unchanged afterwards.
- [x] 6.2 Run one real publish end to end with a store the user picks, push both checkouts, and re-register on a second machine. Verify: `openspec list` in the code repo shows its changes from the new path, and `openspec store doctor <id>` is clean.
  - Ticked before the second-machine check; the user confirmed on 2026-12-24 that it has since passed.
