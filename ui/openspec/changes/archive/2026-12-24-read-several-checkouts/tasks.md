# Tasks

Started after `switch-to-openspec-store` was archived (done).

## 1. Settings
- [x] 1.1 Read `OPENSPEC_UI_STORE_DIR` as a list in `config.py` (split on `os.pathsep`, drop blanks, expand `~`, keep the first of repeated folders). Verify: `tests/test_roadmap_api.py` settings cases for unset, blank, one, two, a repeat in another spelling, and a trailing separator.

## 2. Engine
- [x] 2.1 Give `RoadmapTool` the list, refuse an entry that is not a folder naming `OPENSPEC_UI_STORE_DIR` and the entry, and run `locations --json --store <dir>` once per checkout. Verify: the stub command records one call per checkout, in order, and a call with no `--store` when none is set.
- [x] 2.2 Merge the answers by id with the code-folder rule and add `checkout` and `checkout_name` to each repo. Verify: tests for each repo getting its own checkout's record, the holder recording none, nobody recording one, and a store held outside the configured checkouts.
- [x] 2.3 List the checkouts in `GET /roadmap/tool` and the `store` block of `GET /settings`; no process is started for the first. Verify: API tests for none, one and two checkouts, and that `/roadmap/tool` runs no command.

## 3. Page and docs
- [x] 3.1 Show each checkout on the Settings page's "Repo store" block. Verify: page tests for none ("the command's own"), one and two.
- [x] 3.2 Document the list form in the README configuration table and "Switching the store command". Verify: the example `export` line parses to two checkouts in a test.
- [x] 3.3 Run the whole suite, then list repos against the two real checkouts with the installed tools. Verify: `pytest` passes, and `zinet` and `ui` both show a code folder where each alone shows only one.
