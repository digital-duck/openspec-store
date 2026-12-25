## Context

Observed 2026-12-07: 17 failed, 981 passed, 8 skipped in ~70 s (`spl123` env). Causes below come from assertion output and are hypotheses until triaged.

## Goals / Non-Goals

**Goals:** green `pytest` on this machine; env-dependent tests skip with reasons; no test relies on local manual state.
**Non-Goals:** CI, linting, refactoring recipes or the domain-graph library, changing language behavior.

## Decisions

- **Fix the wrong side.** For each failure, determine whether the test or the production/data file is wrong. Do not weaken an assertion just to pass. If the code or data is wrong, fix it and say so in the commit.
- **Morphology (9), decided 2026-12-07 (option 1):** `english_morphology_graph.yaml` was redesigned to 3 primitives (`stem`, `prefix`, `suffix`) with the 13 bricks as tier-1 *instance bricks*. Keep the YAML. Extend `graph_lib.verify_character_lego` so a brick is a primitive or an instance brick (new `graph_lib.instance_bricks`), and compare `pieces` against derived bricks. Primitive-only domains behave exactly as before (verified by `test_chinese_characters_domain.py` and the other domain tests). Rewrite the three stale shape/invariant tests to the new design.
- **Style/recipe text tests (5):** prefer asserting parsed structure (declared inputs, presence of a style-guide step via the parser/AST) over substring matches on recipe source. Alternative: keep the substring checks and update them. Choose the AST approach only if it is no more complex than updating strings.
- **Mathlib (2), root cause found:** `mathlib_available()` only checked that `.lake/packages/mathlib` exists. Here the package is pulled but the tracked `lakefile.toml` has the mathlib `[[require]]` block commented out (`setup_lean.sh --with-mathlib` uncomments it), so `import Mathlib` fails inside the repl and every check returns False (`Unknown constant CoeFun`). Fix: the probe now also requires an enabled mathlib `[[require]]` in `lakefile.toml`, so the tier skips with its provisioning hint in that state. Verified: with the require enabled (scratch copy via `SPL_LEAN_PROJECT_DIR`) all 30 Lean tests pass. To run the tier locally, run `setup_lean.sh --with-mathlib`.
- **ReAct integration (1), root cause found:** `tests/examples/react_agent.spl` symlinks to the cookbook recipe, which expects `calc_growth_rate` from `cookbook/006_react_agent/tools.py` (the CLI's `--tools` flag). The test never loaded it. Fix: the test loads that module with `spl.tools.load_tools_module` (restoring the global registry afterwards) and registers the tool on the executor.

## Risks / Trade-offs

- Skipping can hide real regressions. Mitigation: skip only on an explicit capability probe, never on a broad exception.
- Some failures may share one root cause or turn out to be real bugs; the task list allows re-grouping.
