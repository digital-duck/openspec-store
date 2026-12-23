# Tasks

All paths are in the zinet repo. Run `pytest` after each group. Each new test must fail before its fix and pass after it.

## 1. Loading errors and input spellings (io.py, cli.py)

- [x] 1.1 F1: in `_read`, turn `yaml.YAMLError` into a `ValueError` naming the file, line and column without quoting source text; add `yaml.YAMLError` to the exceptions `cli.main` maps to exit 2. Verify with a `test_io.py` test on `primitives: [` and a `test_cli.py` test that `zinet validate bad.yaml` and `zinet prettify bad.yaml` exit 2 with no traceback.
- [x] 1.2 F6: only a `None` document is an empty graph; any other non-mapping top level raises "top level must be a mapping". Verify with parametrized tests for `[]`, `0`, `''`, `[1]` (error) and an empty or comment-only file (empty graph).
- [x] 1.3 F4: in `_read`, turn a numeric `version` into a string and `None` for `imports` and the three layer keys into `[]`, before the supported-version check. Verify with tests for `version: 1.0` (loads), `version: 2.0` (still rejected), a bare `primitives:` (loads), and that `tests/test_schema.py` still passes without regenerating the schema.
- [x] 1.4 F7: build the message for a schema failure from `errors(include_input=False)` (path, field and reason only). Verify with a test where an imported file has `password: hunter2` as an unknown key: the error names the file and key and does not contain `hunter2`.

## 2. Imports and duplicates (io.py, validator.py)

- [x] 2.1 F3: track resolved paths already merged during one load and skip them; keep the ancestor stack for cycle detection. Verify with a diamond-import test (A imports B and C, both import D) that loads with D's nodes once, and that the existing cycle test still raises "import cycle".
- [x] 2.2 F2: raise the duplicate-id load error only when the two definitions come from different files; keep same-file duplicates in the merged graph. Verify that a cross-file duplicate still fails naming both files (existing test) and that `zinet validate` on a file with `id: a` twice, in one layer and across layers, prints `duplicate_id` and exits 1.
- [x] 2.3 F2: make `validate` report each duplicated id's `orphan` warning once. Verify with a validator test that a duplicated, isolated id yields one `duplicate_id` error and one `orphan` warning; confirm `slice` and `diff` on such a file exit 2 with a clear message.

## 3. Round trip and validator rules (io.py, validator.py)

- [x] 3.1 F5: in `to_yaml`, put each node's original `meta` back after the JSON-mode dump so YAML-native values keep their type. Verify with a test that a graph with `meta: {when: 2024-01-01, n: 1}` is equal after dump then load, and that `test_dump_then_load_round_trips` and the prettify tests still pass.
- [x] 3.2 F8: add the `duplicate_dep` warning to `validate`. Verify with a test that `deps: [a, a]` gives one warning and no errors, and that the bundled fixtures still validate with no errors.

## 4. Documentation, release and checks

- [x] 4.1 F8, F9: in `docs/SPECIFICATION.md` add the `duplicate_dep` row, correct the layer table so applications may depend on primitives and concepts, describe the duplicate-id and repeated-import rules in section 5, and update the "implemented by zinet" version. In `CLAUDE.md` name the optional checks `reducible` and `connected` (the issue codes are `not_reducible` and `disconnected`). Verify by reading each changed paragraph against the new tests.
- [x] 4.2 Add a 0.3.0 entry to `CHANGELOG.md` with the behaviour changes (F2, F3, F4, F5, F6) under "Changed" and the rest under "Fixed", naming that callers who relied on `load_graph` raising for duplicate ids must call `validate`. Bump the version to 0.3.0 in `pyproject.toml` and `src/zinet/__init__.py`. Verify that `zinet --version` prints `zinet 0.3.0`.
- [x] 4.3 Check sibling repos for callers that depend on the old behaviour (`grep -rn "load_graph"` in SPL, ConceptBook, graph-code, GraphLang, work-graph, Solver, using `ZINET_SOURCES_DIR` as the characterization generator does). Verify by listing each use and whether it needs a change; report any that do.
- [x] 4.4 Integration: run the whole `pytest` suite, with `node` and headless Chrome available if possible so `test_vis_page.py` is not skipped, and confirm `tests/characterization/golden/` is unchanged (`git status`). Verify the suite passes and the goldens show no diff.

## Workflow follow-up

- Archive the change after the fixes are merged, so `zinet/graph-loading` becomes a durable spec in the store.
