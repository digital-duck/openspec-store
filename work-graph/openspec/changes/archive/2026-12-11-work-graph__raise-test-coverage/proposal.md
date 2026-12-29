# Proposal

## Why

`work-graph__harden-and-tidy` raised the three weakest modules above 90% and left the rest of the package between 77%
and 92%. What remains is not stray lines but whole branches that no test reaches: the clone and open reports, the
`ui` launcher, git failures in `sources.py` and `syncing.py`, `assign_uids`, the LLM and architecture paths of the
processors, and the session hooks' error paths. These are the places a refactor or a dependency upgrade breaks
without any test noticing, and the first change showed that reading them against the code is cheap.

## What Changes

- New tests for the branches the coverage report lists in `syncing.py`, `refs.py`, `processors.py`,
  `claude_import.py`, `claude_code.py`, `cli/build.py`, `cli/explore.py`, `sources.py`, `schema.py` and `viz.py`.
- A baseline and an after table in this change, measured the same way both times (UI tests included), so the numbers
  can be compared.
- Target: every module above at or over 95%, except `processors.py` and `syncing.py` at 92%. A line left uncovered
  is listed with the reason (for example, a guard that cannot be reached without breaking the OS) instead of being
  forced.
- No source changes. If a new test exposes a bug, it is recorded and fixed in a follow-up change unless the fix is a
  one-line correction with the failing test written first.

Out of scope: the `examples/senior-watcher` demo and its four failing tests (left alone by decision), modules
already above 91% (`area.py`, `links.py`, `recipes/__init__.py`, `cli/_common.py`), and `ui/streamlit/app.py` beyond
what `tests/test_ui.py` already drives.

## Capabilities

### New Capabilities

None. This change adds tests only; no behaviour is specified or changed, so it sets `skip_specs: true`.

### Modified Capabilities

None.

## Impact

- Code: `tests/` only (new files `tests/test_sources.py`, `tests/test_cli_reports.py`, and additions to existing test
  files); nothing under `src/`.
- Dependencies: none new (`pytest-cov` is already in the `dev` extra).
- Risk: tests that touch git, a model or Streamlit must not depend on this machine; they use a local bare repository,
  a patched model call and a patched launcher.
