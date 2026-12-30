# Proposal

## Why

`main` currently has 17 failing tests (981 pass, 8 skip) and no CI, so the red suite goes unnoticed and erodes trust in the 1,000-test suite. Some failures are environment-dependent tests that fail instead of skipping, which contradicts the repo's stated convention that Sage/Lean-dependent tests skip when tools are absent.

## What Changes

- Triage and fix the 17 failures, grouped by cause:
  - `test_english_morphology_domain.py` (9): domain graph data and structural verifier disagree. Decide per failure whether the data or the test is wrong, and fix that side.
  - `test_style_profiles.py` and `test_layer4_recipes.py` (5): tests assert on old `answer_on_demand.spl` source text. Update them to assert on current recipe behavior rather than literal source strings where practical.
  - `test_lean_bridge.py::TestMathlibTier` (2): the mathlib probe is too weak; make it also require the lakefile's mathlib `[[require]]` so the tier skips instead of failing.
  - `test_integration.py::test_react_agent_full_pipeline` (1): load the recipe's `tools.py` in the test, as the CLI's `--tools` does.
- Root causes were confirmed during triage; see design.md.
- No change to the SPL language, CLI, or runtime behavior.

## Capabilities

### New Capabilities
- `spl-py/test-suite`: what a green, portable test run means for this repo (environment-dependent tests skip, tests do not depend on machine-local state).

### Modified Capabilities

## Impact

- Files: `tests/test_english_morphology_domain.py`, `tests/test_style_profiles.py`, `tests/test_layer4_recipes.py`, `tests/test_lean_bridge.py`, `tests/test_integration.py`; production: `cookbook/074_concept_book/graph_lib.py` (`verify_character_lego`, new `instance_bricks`) and `spl3/lean_bridge.py` (`mathlib_available`).
- Out of scope: adding CI (separate change `add-ci`), lint/type tooling, refactoring recipes.
