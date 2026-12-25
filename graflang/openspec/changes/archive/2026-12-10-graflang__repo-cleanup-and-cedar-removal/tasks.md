# Tasks

## 1. Test reliability (A)
- [x] 1.1 Reproduce the `tool_embeddings` v1/v2 mismatch twice; confirm whether the cause is run-to-run noise
- [x] 1.2 Make that comparison tolerant or deterministic; verify the test passes three runs in a row
- [x] 1.3 Run `pytest` in the `graf` env without `-x`; record failures and `--durations=15`; verify nothing else fails or file each

## 2. Repo hygiene (B)
- [x] 2.1 List tracked run artifacts; check no test or doc reads them as fixtures
- [x] 2.2 `git rm --cached` them and extend `.gitignore`; verify `git status` is clean after a test run and the suite passes

## 3. Delete the Cedar compiler (C)
- [x] 3.1 Grep for every reference to `grafc.cedar`; remove the package, its tests and the references
- [x] 3.2 Update CLAUDE.md and docs; verify `graf compile --lang rust --dry-run` and the suite pass

## 4. Docs and gaps (D, E)
- [x] 4.1 Align README claims with the code (Rust compile, Cedar enforcement)
- [x] 4.2 Point the README MUTATE bullet at the existing example `cookbook/assembler` (schema, Cedar policy and tests already exist; no new recipe needed)
- [x] 4.3 Reword gaps #7, #8, #26; mark #5 and #18 closed in `readme-design.md`

## 5. Finish
- [x] 5.1 Validated with `openspec validate --strict`; code repo committed first, then the store (owner's order)
