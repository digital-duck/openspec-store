# Tasks

Baseline: `python -m pytest -q` gives 273 passed, 4 failed (the `senior-watcher` four, out of scope) and 1 xfailed
(the test this change turns into a normal one). Decisions are in design.md.

## 1. Tests first

- [x] 1.1 In `tests/test_processors.py`, remove the `xfail` from `test_a_layer_node_that_is_not_a_mapping_is_a_warning_not_a_crash` and add tests for a layer that is a string and a group that is a string; verify all three fail for the right reason (an `AttributeError`) before the fix

## 2. Fix

- [x] 2.1 In `p_arch`, guard the `_validate` call and add the one warning with the file, the exception name and its first line; verify with a test that patches `validate` to raise and checks the warning text and that the valid components remain
- [x] 2.2 In `p_arch`, skip a layer or group that is not a mapping; verify the string-layer and string-group tests from 1.1 now pass and still list the valid components

## 3. Close

- [x] 3.1 Run the full suite and the coverage command used by `work-graph__raise-test-coverage`; verify 4 failed (the same four), no xfail left in `tests/test_processors.py`, and `processors.py` still at 100%
- [x] 3.2 Validate the change; verify `openspec validate work-graph__arch-malformed-warns --strict --store graph-store` passes (the archived `coverage-baseline.md` of the previous change is left untouched)

## Workflow follow-up

- Commit and push the store first, then this repo, asking before each push.
- Archive the change after review; its delta syncs the new scenario into `work-graph/build-pipeline`.
