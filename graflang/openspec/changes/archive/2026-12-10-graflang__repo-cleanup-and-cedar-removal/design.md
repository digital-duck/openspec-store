# Design

## A. Test reliability
First reproduce: run `tool_embeddings` v1 and v2 twice and diff. If the output varies run to run, compare rounded values
(or the shape and types) in `test_cookbook_pocketflow_v2.py` for that recipe only; do not loosen other recipes. Then run
`pytest` in the `graf` env without `-x`, record every failure, and fix or file each. Use `--durations=15` to find the slow tests.

## B. Untracking
`git rm -r --cached` the SQLite files, `*_status.json` at the root, `.spl/` run caches, `experiments/**/output-*`,
`cookbook_pocketflow/**/output/`. Check first that no test or recipe reads a tracked file as a fixture
(`experiments/code_pipeline/results/*.db` may be cited by its README; if so keep those and say so). Add the patterns to `.gitignore`.

## C. Cedar deletion
`grep -rn "grafc.cedar\|grafc/cedar"` for imports, CLI hooks, docs. Remove the package and its tests, then run the suite.
`graf compile --lang rust` must still work as the experimental stub. Update CLAUDE.md (architecture and Commands sections).

## D/E. Docs and gaps
README edits are wording only. The MUTATE example is a small recipe in `cookbook/` with a GUARD, validated by `graf validate`
and run under the `mock` adapter in a test. Update the gap table last.

## Risks
- Untracking a fixture breaks a test: mitigated by running the full suite after B.
- Deleting Cedar code that something imports: mitigated by grep and the suite after C.

## Findings during apply (2026-12-10)
- A: the `tool_embeddings` mismatch came from `OPENAI_API_KEY` in the developer's shell: the recipe fell back to the environment and made a real API call. Fix: `tests/conftest.py` removes provider keys in the default offline mode (`--mode no-llm`).
- B: 15,023 files are tracked as run artifacts (mostly `cookbook*/**/output/<recipe>-claude_cli-.../nodes/`), not ~50. No test reads them. Keep tracked: `experiments/code_pipeline/results/*.db` (experiment data the README and `analyze.py` cite). Untrack the rest; the working tree is left as is.
- A (full run, no `-x`): 2009 passed, 5 skipped, 2 failed, 17 min. Both failures were stale tests from the `graf util` commit: the command-list test lacked `util`, and `test_md2html_cmd` now skips without the `format` extra (dd-format). Slowest: `heartbeat`, `chat`, `cli_hitl` (~122 s each) and `lead_generation` (112 s) in `test_cookbook_pocketflow_v2.py`, probably a built-in wait or timeout. Filed, not changed.
- C: more than the package depended on it. Also removed: `grafc/cedar_compiler.py`, the unused `grafc/visualizer.py`, `tests/cedar_diff_support.py`. `grafc/compiler.py`, `grafc/cli.py` and `rust_gen/codegen.py` no longer compile policies. Behaviour change in the experimental Rust target: the generated `policies.rs` denies every GUARD (the old dispatcher ended in `_ => true`, allow by default); Cedar files are still copied to `resources/policies/`.
- E: gap #5 was stale. MUTATE already has a schema, `cookbook/assembler` with a Cedar policy, and tests, so no new recipe was added; the README links the example. #7, #8, #26 are reworded to say what the code does and stay open for the owner to confirm; #5 and #18 are marked resolved in `readme-design.md`.
- B: also ignored `.spl/`, `output-*/`, `*.db` (except experiment results), the status JSONs and `chain_of_thought_trace.md`.
- Final full run: 1995 passed, 6 skipped, 0 failed (17:48); `git status` showed no test-written files. Tracked files 16,546 -> 1,537.
