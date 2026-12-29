# Tasks

## 1. Checkout module and commands

- [x] 1.1 Add `checkout.py` and `openspec-store setup` (files, first commit, refusal of a used folder, `--dry-run`, `--json`); verify in `tests/test_checkout.py` with real git, including a `register` into the new checkout and a refused first commit
- [x] 1.2 Add `openspec-store connect` (folder or URL, `--only`, `--none`, skipped ids, `--dry-run`, `--json`); verify with a local git remote and a fake `openspec`
- [x] 1.3 Add `openspec-store backup` (state, `--remote`, `--push`, `--allow-public`, `--json`); verify with a bare local remote and stubbed visibility: private, public, unknown, diverged remote and a different remote
- [x] 1.4 Refuse URLs with credentials in all three; verify the token is in neither the output nor any command run

## 2. Register

- [x] 2.1 Record the location of an already registered repo in the checkout that holds its store and refuse another `--store`; verify in `tests/test_locations.py`

## 3. Documentation and release

- [x] 3.1 Describe the three commands in both READMEs, `docs/DEV/store-design.md` and the skill, replacing the clone-and-loop instructions; verify each documented command runs with `--dry-run` or `--help`
- [x] 3.2 Set the version to 0.2.0 and run the whole suite; verify it passes and `openspec validate add-checkout-setup --strict` is clean

## Workflow follow-up

- Publish 0.2.0 to PyPI before the Console release that needs it (owner).
