# Verify: test-evidence-audit

## What this covers

> 3.2 **(owner)** Open `add-dashboard-page` in the Console, read its evidence in the `review` tab, sample three citations and say whether this is enough to review by

A person is needed because only you can judge whether the evidence is enough to review by, and the new button and tab have not been looked at in a real browser.

Already covered: 927 tests pass (6 opt-in tests skipped), including page tests of the button, the tab and the setting with a stubbed store command. The real `openspec-store evidence` command was run for `add-dashboard-page` and for this change.

## Before you start

About 10 minutes. No agent turn is needed except for check 6. Restart `openspec-console serve` and `openspec-console ui` when no turn is running. "Run test evidence" rewrites `evidence.md` in the change's folder of the store.

## Checks

1. Open the Console, repo `ui`, view Changes, change `add-dashboard-page`, tab `review`.
   - [ ] the report is under "Test evidence", its table is readable, and there is no Approve button for it
2. Press **Run test evidence**, above "Snapshot name".
   - [ ] a message says where the report was written, and it reports 37 scenarios: 34 covered, 3 gaps (the `roadmap-page` scenarios, outside the pilot)
3. Pick three rows, open each cited test and compare it with the scenario's THEN step in the spec.
   - [ ] each test really checks it
4. Switch to the Specs and Milestones views.
   - [ ] the button is not there
5. In Settings, Agent, pick `ui` under "Repos audited for test evidence" and save.
   - [ ] it is still picked after reloading the page
6. Optional, costs a turn: ask the agent what the Console told it about test evidence.
   - [ ] it names the IDs, the `Covers:` and `TEST` lines and the report command

## If something fails

Any unticked box. Note the change, what you saw and, for check 3, the scenario ID.

## Clean up

Untick `ui` in Settings and save if you do not want its turns to ask for evidence.

## Result

- Who and when:
- Commit:
- Model or versions used:
- Failed checks and what you saw:
- Not checked:

## Verdict

<!-- Yours: is this what was wanted? Then sign off above this document in the Console. -->
