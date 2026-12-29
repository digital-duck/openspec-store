# Design

## Context

`workgraph.cli:main` is the console entry point and lives in one module (`cli.py`, about 720 lines). It holds a
`FullHelpGroup` click group, a `_cmd` helper that registers each `cmd_*` function, and every command's code. Two
fallbacks hide their cause: `processors._shipped_error_codes` returns an empty set on any exception, and
`refs._same_content` returns `False` on any exception. See proposal.md for why they matter.

## Goals / Non-Goals

**Goals:**
- A degraded input names its cause in the place the user already looks (build warnings, the stale-file note).
- The CLI is split without changing any command, option, help text or output.
- Specs describe today's behaviour so later changes have something to be checked against.

**Non-Goals:**
- Changing `except Exception` blocks that must never raise (the Claude Code hook handlers in `claude_code.py`) or
  that already report the error (`llm.py` doctor check).
- Splitting `processors.py`. It is the next-largest file but has one registry and one dispatch, so a split would not
  reduce coupling the way the CLI split does.

## Decisions

**1. Report a swallowed catalogue error through the processor's own warnings.**
`p_graflang` already returns a result dict that the pipeline turns into `"<project>: <warning>"` lines. So
`_shipped_error_codes` returns `(codes, problem)` where `problem` is `None` or a short string, and `p_graflang` adds
it to its warnings once per project. Alternatives: `logging` (no handler is configured, so it would print nothing by
default) and printing to stderr from the helper (bypasses the warnings list that `build` and the UI show). The
warnings list is the existing channel.

**2. Replace `refs._same_content` with `_compare`, which also returns the reason.**
`stale_notes` was its only caller, so no bool wrapper is kept. `_compare(y, j)` returns
`(same: bool, error: str | None)`; `stale_notes` appends `(could not compare: <error>)` to the "newer than" note
when `error` is set.

**3. Turn `cli.py` into a package, one module per command group, keeping `main` in `__init__`.**
`workgraph/cli/__init__.py` defines the group and imports the group modules, which register their commands through
`_cmd`. The entry point `workgraph.cli:main` and `python -m workgraph` keep resolving, and `tests` that import
`workgraph.cli` need no change. The first task maps the commands into groups; the likely groups are build and query,
`utils`, Claude Code integration and sync. Alternative: leave `cli.py` and extract only the `utils` group. That cuts
less and leaves two layouts to explain.

**4. Specs are written from current behaviour, with scenarios taken from existing tests where they exist.**
No behaviour is changed to fit a spec. If writing a scenario shows a bug, it is recorded as a task, not fixed
silently.

**5. Measure coverage before writing tests.**
Task 4.1 runs `pytest --cov` (installing `pytest-cov` into the dev extra only if it is missing) and lists
modules under a threshold chosen from the result, so the work follows evidence instead of a guess.

## Risks / Trade-offs

- [The split changes import paths of private helpers] → grep tests and `plugin/` for `workgraph.cli` imports first;
  keep re-exports in `__init__` for anything they use; the existing suite is the check.
- [`click` registration order changes the help listing] → compare `workgraph --help` and each group's help before and
  after the split, and require them to be identical.
- [Warning text could break tests that pin warning lists] → the new line appears only when the catalogue is
  unreadable, which tests do not exercise today; run the full suite.
- [The four `senior-watcher` tests fail throughout] → they are excluded from "suite green" for this change by
  decision; every other test must pass.

## Migration Plan

No data or format change. Land the warnings first (small, independent), then the CLI split, then specs, then tests.
Each group is its own commit so any can be reverted alone. Commit and push the store first, then this repo.
