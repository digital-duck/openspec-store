# Coverage baseline (task 4.1)

Measured with `python -m pytest -q --ignore=tests/test_ui.py --cov=src/workgraph` after groups 1 to 3 (143 passed,
4 failed: the known `senior-watcher` tests). `pytest-cov` was not installed; it is now in the `dev` extra.

Total 80.5% of 3543 statements.

| Module | Stmts | Cover |
|---|---|---|
| `ui/streamlit/app.py` | 216 | 0.0% (measured without `tests/test_ui.py`, which drives it) |
| `__main__.py`, `cli/__main__.py` | 2 each | 0.0% (two-line shims) |
| `cli/tools.py` | 127 | 41.7% |
| `cli/home.py` | 114 | 45.6% |
| `llm.py` | 77 | 63.6% |
| `cli/build.py` | 71 | 77.5% |
| `cli/__init__.py` | 31 | 80.6% |
| `syncing.py` | 311 | 81.0% |
| `cli/explore.py` | 127 | 81.1% |
| `refs.py` | 133 | 81.2% |
| `sources.py` | 38 | 84.2% |
| `claude_import.py` | 172 | 86.0% |
| `processors.py` | 377 | 86.2% |
| `schema.py` | 81 | 87.7% |
| `viz.py` | 42 | 88.1% |
| `claude_code.py` | 171 | 89.5% |
| `links.py` | 34 | 91.2% |
| `area.py` | 255 | 91.4% |
| `recipes/__init__.py` | 63 | 92.1% |
| `cli/_common.py` | 66 | 92.4% |
| `tracking.py` | 72 | 94.4% |
| `store.py`, `migrate.py`, `query.py`, `progress.py`, `domains.py` | | 96.0% to 97.8% |
| `paths.py`, `analyze.py`, `convert.py`, `pipeline.py` | | 100% |

## Selection for 4.2

Threshold: under 70%, excluding the UI (covered by `tests/test_ui.py`) and the two shims. That gives three modules, in
this order:

1. `cli/tools.py`: the `utils` commands `areas`, `migrate`, `show-llm`, `doctor`, `check`, `convert` and the unreached
   branches of `domains`.
2. `cli/home.py`: `init`, `track`, `hook`, `claude-setup`, `import-claude` and the `sync` actions.
3. `llm.py`: the backend readiness checks (`check_backend`) and the login probe.

Modules between 77% and 90% are left for a later change: each gap there is a few branches, not a whole command.

## After 4.2

29 tests added: `tests/test_cli_tools.py` (10), `tests/test_cli_home.py` (9), and 10 in `tests/test_llm.py`.
Suite: 172 passed, 4 failed (the same `senior-watcher` four).

| Module | Before | After |
|---|---|---|
| `cli/tools.py` | 41.7% | 92.9% |
| `cli/home.py` | 45.6% | 97.4% |
| `llm.py` | 63.6% | 98.7% |
| All of `src/workgraph` except `ui/streamlit/app.py` (3327 stmts) | 85.7% | 91.0% |

The "before" run left out `tests/test_ui.py`, so `ui/streamlit/app.py` showed 0%. With it included it is 81.9%, and the
whole package is 90.5%. The row above compares like with like.

## Notes

- Modules from 77% to 90% were not touched, as decided above.
- A bug found by a new test is recorded in the section below, with a failing test first (task 4.3).

## Bugs found

None. The new tests passed against the existing code at the first run; the only wrong thing found was the first draft of
a spec scenario ("every node has a project"), which was corrected in the spec (see `scenario-coverage.md`).
