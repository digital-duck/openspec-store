# Proposal

## Why

Nothing records which test covers which scenario. A developer reviewing or auditing a change has to read the tests and judge, and a scenario with no test looks the same as a tested one. `openspec-store` already knows each repo's specs folder and code folder, so it can check the links for any repo.

## What Changes

- A link format: an ID in a scenario's heading, a `TEST` line under the scenario, and a `Covers:` line in the test's docstring.
- `openspec-store evidence --repo <repo> --change <change>` checks both directions without running anything and saves `evidence.md` in the change's folder, open or archived. `--all` checks the main specs.
- The `openspec-store` skill describes the formats.

**Out of scope:** writing IDs or links (the agent or developer does); judging whether a test proves its scenario; running tests; tests other than pytest; blocking any workflow step; a page to view the report.

## Capabilities

### New Capabilities

- `test-evidence`: linking spec scenarios to the tests that cover them, and reporting what is missing or disagrees.

### Modified Capabilities

None.

## Impact

`src/openspec_store/` (a new `evidence.py`, `cli.py`), tests, README and the skill. No new dependency. openspec-console uses it in change `test-evidence-audit` of the `ui` store.
