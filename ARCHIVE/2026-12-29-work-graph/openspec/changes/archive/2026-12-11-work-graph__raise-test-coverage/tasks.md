# Tasks

Baseline: `python -m pytest -q` gives 172 passed and 4 failed; the 4 are all in `tests/test_senior_watcher_demo.py`
and are out of scope. Every group must leave those 172 passing (plus the tests this change adds). Tests only: nothing
under `src/` changes. Decisions are in design.md.

## 1. Measure

- [x] 1.1 Run `python -m pytest -q --cov=src/workgraph --cov-report=json:<scratch>/cov.json` over the whole suite (UI tests included), and save the per-module table for the ten target modules and the total as `coverage-baseline.md` in this change, with an empty "Left uncovered" section; verify the file lists all ten modules and the total

## 2. Sync: archives and git

- [x] 2.1 Test `_safe_extract` against hostile archives (a member with `../` in its path, an absolute path, a link that leaves the folder) and a plain one, in `tests/test_sync_and_import.py`; verify each hostile archive raises `SyncError` or is refused, nothing is written outside the destination, and the plain archive extracts
- [x] 2.2 Test `guard_tree` for each kind of file it must refuse (a database file, a secret-looking value, anything its docstring lists) and for a clean tree; verify the returned problems name the file and the clean tree returns none
- [x] 2.3 Test `check_private` for a URL it can prove private, one it can prove public, and one it cannot check (`confirmed` false and true); verify the result or the `SyncError` message for each
- [x] 2.4 Test `sync_pull(clone_missing=True)` with a project that has a `url` and no folder, with a bare local repository as the remote, and the case where the clone fails; verify the project is cloned into `<home>/src` and the failure is reported, not raised past the report
- [x] 2.5 Test the remaining branches `coverage-baseline.md` lists for `import_tree`, `_merge_workspace` and `export_tree` (portable workspace entries without a path, a domain file with an unknown domain, parts that are switched off); verify each branch by what lands in the sync tree or the workspace
- [x] 2.6 Re-measure `syncing.py`; verify it is at or over 92% and every line still uncovered is listed under "Left uncovered" with a reason

## 3. Sources, references and schema

- [x] 3.1 Create `tests/test_sources.py`: `fetch` with an existing clone that pulls cleanly, one whose pull fails (a warning and the old clone used), a URL that cannot be cloned (`RuntimeError` naming the URL), and `workspace_from_sources` with two sources of the same name and a source that is not a folder; verify each by the message or the returned workspace
- [x] 3.2 Test `assign_uids` (a uid written once into every node that lacks one, none overwritten, files rewritten only when changed, no duplicates) and the registered-hash branches of `stale_notes` (edited since the last convert, unchanged), in `tests/test_domains.py`; verify the counts and the notes
- [x] 3.3 Test the validation branches of `schema.py` that `coverage-baseline.md` lists (legacy keys, unknown kinds, relations the rules forbid, a node missing its id); verify each yields the documented message from `validate_domain` or `normalize_legacy`
- [x] 3.4 Re-measure `sources.py`, `refs.py` and `schema.py`; verify each is at or over 95% or has its lines listed with a reason

## 4. Command reports

- [x] 4.1 Create `tests/test_cli_reports.py` for `cli/build.py`: `clones` with identical and variant files (the `=` and `~` lines and the counts), `open` with and without LLM items (the grouped list and the "no open items" hint, using a patched model call), and `build` printing the cross-project line and the warnings; verify each output by the counts and names it carries
- [x] 4.2 In the same file, for `cli/explore.py`: `ui` when Streamlit is missing (the exit message), `ui` with `--no-browser` and `--graph` (the command handed to the launcher, with `subprocess.call` patched), `utils context` for a folder that is not tracked (the exit message), and the search path that falls back when no workspace file exists; verify each by the exit message or the argument list
- [x] 4.3 Test `viz` for the branches `coverage-baseline.md` lists in `viz.py`; verify by the file written or the engine's reply
- [x] 4.4 Re-measure `cli/build.py`, `cli/explore.py` and `viz.py`; verify each is at or over 95% or has its lines listed with a reason

## 5. Claude Code sessions

- [x] 5.1 Test the unreadable and odd inputs of `claude_import.py` (a session file that is not JSON, a project folder whose path no longer exists, a nested folder with and without `--include-nested`, titles kept only with `--with-titles`); verify the plan lines and the imported counts, and that no message text is ever stored
- [x] 5.2 Test the error paths of `claude_code.py` (bad JSON on stdin, an event for an untracked folder, a store that cannot be opened, the background rebuild pinning the default workspace); verify each handler returns without raising and prints or logs what the docstrings promise
- [x] 5.3 Re-measure `claude_import.py` and `claude_code.py`; verify each is at or over 95% or has its lines listed with a reason

## 6. Processors

- [x] 6.1 Test the `llm` processor path through a patched `workgraph.llm.complete` (a good reply, a reply that is not JSON, a `BackendLimitError` that stops the pass with a warning, a cached reply that makes no second call), in `tests/test_pipeline.py`; verify the nodes, the warning text and the call count
- [x] 6.2 Test the `arch` processor's warning paths (a file that is not valid YAML, one without `arch: 1`, rule violations when GraphLang is importable) and the frontmatter and annotation branches `coverage-baseline.md` lists for `processors.py`; verify each by the warnings and nodes
- [x] 6.3 Re-measure `processors.py`; verify it is at or over 92% and every line still uncovered is listed with a reason

## 7. Close

- [x] 7.1 Run the full suite and the same coverage command as 1.1; verify 172 passed plus the new tests and the same 4 failures, record the after table in `coverage-baseline.md` next to the baseline, and verify the ten modules meet the targets in proposal.md or are explained under "Left uncovered"

## Workflow follow-up

- Commit and push the store first, then this repo, asking before each push.
- Archive the change after review. It sets `skip_specs: true`, so archiving syncs no main specs.
