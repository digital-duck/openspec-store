# Tasks

## 1. Scenario ids and parser

- [x] 1.1 Write `src/appgraph/trace.py` with the slug rule and a parser from spec markdown to scenario ids (ADDED and MODIFIED sections, REMOVED skipped); `tests/test_trace.py::TestScenarioIds` covers the example ids, hyphen runs, duplicate names and a REMOVED block, and passes
- [x] 1.2 Add the trace function (scenarios plus a `GraphDomain` plus scope in, report out: uncovered, unknown, no covers) and `TestTraceReport` for each scenario of the spec using inline YAML fixtures; passes

## 2. Command and validate

- [x] 2.1 Add `appgraph trace` (`--specs` repeatable, `--capability` repeatable, `--strict`, `--format text|json`, `--out`) with the exit statuses in the spec; a click test runs it on a fixture for exit 0, exit 1 on unknown, exit 1 on uncovered with `--strict`, and the no-scope error
- [x] 2.2 Add `--specs` to `appgraph validate` for a file, listing trace findings with the other findings; a test checks both with and without the option
- [x] 2.3 Add `covers` to the verification key set used by the drift comparison; a `drift_report` test shows a coverage change as `behavior` drift and an old blueprint unchanged

## 3. Docs and a real use

- [x] 3.1 Add `covers:` and `capabilities:` to the verification entries of one real capability (`app-graph/mobile-notes` in `apps/todo-sql/blueprint/mobile/`); `appgraph trace` on it with the store's specs exits 0 and `appgraph validate apps/todo-sql/blueprint` still passes
- [x] 3.2 Document the id rule, `covers:` and the commands in `docs/DEV/BUILD/open-app-spec.md` and the command table of `CLAUDE.md`; the commands in the text run as written
- [x] 3.3 Run the whole `pytest` suite and `openspec validate app-graph__add-scenario-trace --strict`; both pass (done 2026-12-16: 299 passed with Docker up; `test_build_data::test_a_user_server_is_called_through_dd_mcp` and `test_build_declarative::test_todo_sql_files_pass_the_build_checks[backend]` fail the same way on a clean HEAD and are parked by the user)
