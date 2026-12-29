# Tasks

Baseline: `python -m pytest -q --ignore=tests/test_ui.py` gives 130 passed and 4 failed; the 4 are all in
`tests/test_senior_watcher_demo.py` and are out of scope. Every task below must leave the other 130 passing
(plus the tests this change adds).

## 1. Report degraded inputs

- [x] 1.1 Make `processors._shipped_error_codes` return `(codes, problem)` and have `p_graflang` add one warning per project when `problem` is set; verify with a new test in `tests/test_graflang_processor.py` that breaks the catalogue (monkeypatched import failure) and asserts the warning text and that the build still completes
- [x] 1.2 Add `refs._compare` returning `(same, error)`, replace `_same_content` with it (no other caller), and append the reason to the stale note in `stale_notes`; verify with a new test that a YAML file that does not parse produces a note containing "could not compare"
- [x] 1.3 Verify the scenarios in `specs/work-graph/build-pipeline/spec.md` under "Degraded inputs are reported" against the new tests, and run `python -m pytest -q --ignore=tests/test_ui.py` to confirm no other test changed

## 2. Split the CLI

- [x] 2.1 Map every command in `src/workgraph/cli.py` into groups and record the groups in a comment at the top of the new package `__init__`; verify by listing the commands from `workgraph --help` and each group's help and saving the output for comparison
- [x] 2.2 Move `cli.py` to `src/workgraph/cli/__init__.py` and extract one group per module, keeping `main`, `FullHelpGroup` and `_cmd` importable from `workgraph.cli`; verify `python -c "from workgraph.cli import main"` and `python -m workgraph --help` work
- [x] 2.3 Verify the split changed nothing visible: `workgraph --help` and every group's help are byte-identical to the saved output, `python -m pytest -q --ignore=tests/test_ui.py` matches the baseline, and `claude plugin validate plugin` still passes
- [x] 2.4 Update the `cli.py` mentions in `CLAUDE.md` to the package layout and verify with `grep -n "cli.py" CLAUDE.md` that none remain stale

## 3. Capture specs

- [x] 3.1 Check each scenario in the three delta specs against the code and the existing tests (`test_pipeline.py`, `test_areas.py`, `test_domain_map.py`); verify by listing, per scenario, the test that covers it or a new test written for it
- [x] 3.2 Run `openspec validate "work-graph__harden-and-tidy" --strict` and fix any error; verify it exits 0

## 4. Fill test gaps

- [x] 4.1 Run the suite with coverage over `src/workgraph`, record per-module percentages, and choose the modules to cover; verify the table is saved in this change's folder as `coverage-baseline.md`
- [x] 4.2 Add tests for the modules 4.1 selected, one module at a time; verify coverage of each selected module rose and the suite still matches the baseline
- [x] 4.3 For any bug a new test or a spec scenario exposes, add a task here and a failing test first; verify none are left unrecorded by reading `coverage-baseline.md` notes

## Workflow follow-up

- Commit and push the store first, then this repo, asking before each push.
- Archive the change after review.
