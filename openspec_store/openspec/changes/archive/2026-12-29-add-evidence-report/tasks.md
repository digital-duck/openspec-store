# Tasks

Each test written here names the scenarios it covers, and each covered scenario cites it back.

## 1. The report

- [x] 1.1 `evidence.py`: read scenarios, IDs and `TEST` lines, and `Covers:` lines from `tests/` with `ast`; verify with tests for test-evidence.1 to .3 and .9 on a temporary repo
- [x] 1.2 Compare both sides and classify each scenario; verify with tests for test-evidence.4 to .8 and .10
- [x] 1.3 `evidence --repo --change|--all`: output, `evidence.md`, exit codes; verify with tests for test-evidence.11 to .13
- [x] 1.4 Archived changes; verify with tests for test-evidence.14 to .16

## 2. Documentation

- [x] 2.1 Describe the formats and the command in the README and the skill; verify by following the text on one scenario

## 3. Check

- [x] 3.1 Write the `TEST` lines into this change's delta spec, run the report and `pytest`; verify 16 scenarios with no gap, or name each gap and why

## Workflow follow-up

- Release the version that openspec-console will require.
