Start after nothing; the tool is not changed.

## 1. Settings

- [x] 1.1 Add `store_command` and `store_dir` to `Settings`, read from `OPENSPEC_UI_STORE_COMMAND` (falling back to `OPENSPEC_UI_GRAPH_STORE`, blank counts as unset) and `OPENSPEC_UI_STORE_DIR`. Verify: `tests/test_roadmap_api.py` settings cases for default, new names, old name only, both, blank.

## 2. Engine

- [x] 2.1 Give `RoadmapTool` a checkout, a `name` and `info()`; pass `--store <dir>` to `locations --json` only when set; refuse a checkout that is not a folder naming `OPENSPEC_UI_STORE_DIR`. Verify: tests that the stub records `--json` alone and `--json --store <dir>`, and the refusal.
- [x] 2.2 Build error and hint messages (`register <folder>`, not found, too old) from the command's name in `roadmap.py` and `chat.py`. Verify: tests with a stub named `graph-store` and one named `openspec-store`.
- [x] 2.3 Add `GET /roadmap/tool` and a `store` block (with version) in `GET /settings`. Verify: API tests for the payloads, with and without a checkout.

## 3. Pages

- [x] 3.1 Take hint texts of the Console and chat pages from `/roadmap/tool` (`ui/shared.store_name`, `ui/client.roadmap_tool`), falling back to `graph-store`. Verify: the existing Console page tests pass unchanged in text.
- [x] 3.2 Show the "Repo store" table on the Settings page, read-only. Verify: the page tests of 4.3.

## 4. Documentation and checks

- [x] 4.1 README: both settings in the configuration table, a "Switching the store command" section, install steps left on `graph-store`. Verify: read it against the code.
- [x] 4.2 Run the whole suite and a real listing with the installed `graph-store`: nothing set, both set, old name, empty checkout, missing folder, missing command. Verify: `pytest` passes (412 tests) and the listings match the scenarios.
- [x] 4.3 Page tests that the Settings page shows the "Repo store" block with command, version and checkout, and "the command's own" when none is set (task 3.2). Verify: `pytest tests/test_ui_settings.py` passes (9 tests).

## Workflow follow-up

- Set `OPENSPEC_UI_STORE_COMMAND` and `OPENSPEC_UI_STORE_DIR` on the developer's machine when `openspec-store` is published, then change the default in a later change.
- The tool-side change (`OPENSPEC_STORE_DIR`, a `graph-store` alias, a version contract) belongs to the tooling's store.
