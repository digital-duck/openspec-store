# Design

## Context

After `work-graph__harden-and-tidy` the suite is 172 passed and 4 failed (the `senior-watcher` four, out of scope).
Package coverage without the UI app is 91.0%. The remaining gaps in the ten target modules are mostly whole
branches: the `clones` and `open` reports and the "cross-project" and warning lines of `build` (`cli/build.py`), the
`ui` launcher and `utils context` for an untracked folder (`cli/explore.py`), a failed `git pull` or `git clone`
and a duplicate source name (`sources.py`), `assign_uids` and the registered-hash branch of `stale_notes`
(`refs.py`), and error branches of the sync, session-hook and import code. See proposal.md for why.

## Goals / Non-Goals

**Goals:**
- Tests that state behaviour (what a user sees or what is written), so they survive refactors.
- No test depends on this machine: no network, no real `claude`, no real model, no browser, no global git config.
- A before and after table measured the same way.

**Non-Goals:**
- Reaching 100%. A guard that cannot be triggered without breaking the operating system is listed, not forced.
- Changing `src/`. Refactors to make code easier to test belong in their own change.

## Decisions

**1. Fake the outside world at the boundary the code already has.**
Git: a local bare repository in `tmp_path`, with author variables set through `monkeypatch`, as
`tests/test_sync_and_import.py` already does. A failing `git pull` or `git clone` uses a path that is not a
repository. The model: patch `workgraph.llm.complete` (the only call site) with a function that returns canned
text or raises `BackendLimitError`. Streamlit and the browser: patch `subprocess.call` and
`streamlit` availability in `cli/explore.py`. Alternative: run the real tools. Rejected: slow, flaky, and wrong on
a machine without them.

**2. Test through `main([...])` for commands and through the function for libraries.**
A command's output is its contract, so command branches are tested with `main(argv)` and `capsys`, like
`tests/test_cli_tools.py`. Library branches (`syncing`, `schema`, `refs`, `claude_import`, `claude_code`,
`processors`) are tested by calling the function with a small fixture. Alternative: drive everything through the
CLI. Rejected: a library error branch is hard to reach that way and the failure message would not name the cause.

**3. One new file per concern, additions elsewhere.**
New files only where no home exists (`tests/test_sources.py`, `tests/test_cli_reports.py`). Other tests go into the
file that already tests that module, so the suite keeps one place per module.

**4. Measure with the UI tests included.**
The first change's baseline left `tests/test_ui.py` out and had to explain a 0% for the UI app. From here the
command is `python -m pytest -q --cov=src/workgraph --cov-report=json:<file>` over the whole suite. Task 1.1 records
the baseline with that command, so the after table compares like with like.

**5. Uncovered lines are listed with a reason.**
`coverage-baseline.md` in this change gets a section "Left uncovered" naming each such line range and why. A test
written only to touch a line, with no assertion about behaviour, is not accepted.

**6. A bug found by a test is recorded first.**
Write the failing test, mark it `xfail(strict=True)` with the reason, record it in `coverage-baseline.md`, and fix
it in a follow-up change. A one-line fix may land here, with the test, if the user agrees.

## Risks / Trade-offs

- [Tests pin messages that are not part of the contract] → assert on the facts a message carries (a name, a count, a
  path), not on whole sentences, except for messages the docs quote.
- [Git tests are slower] → each uses a bare repository with one commit; keep them to the failure and edge branches,
  since the happy paths are already covered.
- [`processors.py` has several LLM paths that look alike] → test one path per branch through the patched
  `llm.complete`, and say in the baseline which paths share code.
- [The `senior-watcher` four keep the suite red] → compare against the baseline of 172 passed and 4 failed, plus
  the tests this change adds.

## Migration Plan

No data or format change. Each task group is its own commit and can be reverted alone. Commit and push the store
first, then this repo, asking before each push.
