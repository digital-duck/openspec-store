# Design

## Context

See proposal.md. A trial with OpenSpec 2.4.1 showed that an ID in a scenario heading and a `TEST` line pass `openspec validate --strict` and are copied into the main spec by `openspec archive`.

## Goals / Non-Goals

**Goals:** the behaviour in `test-evidence`, usable in a terminal by any repo of a store.

**Non-Goals:** changes to OpenSpec or `zinet`; coverage measurement.

## Decisions

**Links are written on both sides.** The spec reads on its own, and the test says why it exists. The two can drift, so every report compares them.

**Formats.** Heading: `#### Scenario: <name> [<capability>.<n>]`; the next number is one above the highest used in that capability, open changes included. Spec line: ``- **TEST** `tests/test_x.py: test_name` `` (`Class::test_name` for a method), or `- **TEST** manual: verify.md check <n>`. Docstring line: `Covers: a.1, a.2` on a test function; module docstrings do not count. A parametrized test is cited by its function name.

**Reading.** Tests are parsed with `ast`, never imported. Only files under the code folder's `tests/` are read.

**Folders.** `--repo` takes a store id or a path, as `roadmap` does, so a worktree is checked by giving its path.

**Which scenarios need an ID.** Open change: those under ADDED, and those under MODIFIED whose name is not in the main requirement. Archived change: all in its delta specs, matched to the main specs by requirement and name without the ID. Any scenario with an ID is audited.

**Output.** `evidence.md` carries the date and the code repo's commit, and is overwritten by the next run; git keeps the history. `--all` prints only. The exit code is 0 when the report ran, gaps or not.

**State.** Everything is in git: spec files, test files and `evidence.md`.

## Risks / Trade-offs

- [A citation does not prove the scenario is tested] → the report says so; the developer samples.
- [A report on an old change describes today's tests] → it states date and commit.
- [Two open changes take the same number] → reported as a duplicate ID.
