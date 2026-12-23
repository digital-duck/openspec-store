# Proposal

## Why

A review of graflang on 2026-12-10 found four things that make later work harder to verify:

- `pytest -x` stopped at `tests/test_cookbook_pocketflow_v2.py[tool_embeddings]` (515 passed, 1 failed, 10 min). The v2 output
  differs from the original's although the printed lists look identical; suspected embedding float noise, not yet confirmed.
  The suite after that test never ran.
- About 50 run artifacts are tracked: SQLite files (`.spl/*.db` under `experiments/code_pipeline/output-*`, `results/*.db`,
  `tasks.db`, `database.db`), root-level `*_status.json`, and a traced `cookbook_pocketflow/tracing/output/...` run.
- `graphlang/grafc/cedar/` is a ~1,500-line hand-written Cedar compiler that passes 4 of its 14 tests (gap #18). The runtime
  already uses the official engine (`cedarpy`). The owner decided: delete it.
- README claims (Rust compilation, Cedar enforcement) run ahead of the code, and gaps #5, #7, #8, #26 are open in wording or example.

## What Changes

- A. Make the `tool_embeddings` comparison deterministic or tolerant; run the full suite without `-x`; list the slowest tests.
- B. Untrack the run artifacts (`git rm --cached`), extend `.gitignore`, keep history as is (no rewrite).
- C. Delete `graphlang/grafc/cedar/` and its tests (`tests/test_cedar_compiler.py`, `test_policy_slicer.py` if they only cover it);
  remove references (imports, CLI, CLAUDE.md, docs); close gap #18 as "deleted, official engine only".
- D. Align README with what exists: mark Rust compile and Cedar compile as not implemented or experimental.
- E. Add a MUTATE example (gap #5); reword gaps #7, #8, #26 (token-passing dataflow is the documented departure; Cedar's role
  is GUARD/MUTATE checks).

## Capabilities

### New Capabilities
- `graflang/repo-integrity`: the test suite passes offline and the repo tracks sources only, not run output.

### Modified Capabilities
None.

## Out of scope

Repairing the Cedar compiler; rewriting git history; interaction-net semantics; real-LLM test changes.

## Impact

Code: `graphlang/grafc/cedar/`, `grafc/cli.py` (if it references it), tests, `.gitignore`, `README.md`, `CLAUDE.md`, one cookbook recipe.
Private notes: `zinets/docs/graph-vision/claude/readme-design.md` gap table (#5, #7, #8, #18, #26).
