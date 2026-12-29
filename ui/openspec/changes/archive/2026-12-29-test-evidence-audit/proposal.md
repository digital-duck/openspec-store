# Proposal

## Why

`openspec-store evidence` (change `add-evidence-report` of the `openspec-store` store) reports which scenarios have tests. The Console is the UI over it: the developer chooses the repos where the agent keeps the links as it works. Work already archived has no links, so one change is backfilled to try an audit after the fact.

## What Changes

- The Settings page chooses the repos where the test evidence audit is on. It is off by default.
- A turn in such a repo asks the agent to give new scenarios IDs, write both links, run the report and tell the developer the gaps.
- A change's `evidence.md`, when there is one, is shown in its `review` tab, open or archived.
- A "Run test evidence" button in the sidebar of the Changes view runs `openspec-store evidence` for the selected repo and change.
- Pilot: the `change-board` scenarios of the archived `add-dashboard-page` get IDs and links, weak tests are completed or left as gaps, and its `evidence.md` is written.

**Points where the developer must answer:** none added, changed or removed.

**Out of scope:** the report itself; running the report for all specs from the Console; blocking apply or archive; backfill of other changes; asking for links in work done outside the Console.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `app-settings`: a setting for the repos where the test evidence audit is on, and what it adds to their turns.
- `roadmap-api`: a change's documents come with its test evidence, and the engine can run the report.
- `roadmap-page`: the review tab shows the test evidence, and a button runs the report.

## Impact

`src/openspec_ui/` (`app_settings.py`, `api.py`, `chat.py`, `roadmap.py`, `ui/settings_page.py`, `ui/console_page.py`), tests, `docs/DEV/console-design.md`, a newer `openspec-store`, and the `change-board` main spec (IDs and links only). No database change.
