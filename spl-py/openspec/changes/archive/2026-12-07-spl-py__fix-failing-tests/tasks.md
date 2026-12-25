## 1. Triage

- [x] 1.1 Re-run `pytest` in `spl123` and record the current failure list; confirm it still matches the 17 in the proposal
- [x] 1.2 For each group, check `git log` for the test and the data/recipe it exercises, and decide which side is wrong

## 2. Fixes

- [x] 2.1 Morphology: extend `verify_character_lego` with instance bricks and update `tests/test_english_morphology_domain.py` so all 9 pass
- [x] 2.2 `tests/test_style_profiles.py` and `tests/test_layer4_recipes.py`: align the 5 tests with current `answer_on_demand.spl`
- [x] 2.3 `tests/test_lean_bridge.py::TestMathlibTier`: make `mathlib_available()` require an enabled lakefile require so the tier skips instead of failing
- [x] 2.4 `tests/test_integration.py::test_react_agent_full_pipeline`: load the recipe's `tools.py` instead of relying on a promoted TOOL_API library

## 3. Verify

- [x] 3.1 Run full `pytest` in `spl123`: zero failures
- [x] 3.2 Confirm skips report clear reasons (`pytest -rs`)
- [x] 3.3 Run `openspec validate spl-py__fix-failing-tests`
