# Proposal

## Why

OpenSpec specs say what an app must do, in WHEN/THEN scenarios; the blueprint says how it is built and which tests check each node. Nothing connects the two, so a scenario can have no test and a test can check nothing anyone asked for, and neither shows until something breaks. This is the first step of `docs/DEV/BUILD/open-app-spec.md`; the derived task list that follows needs this link to exist.

## What Changes

- A blueprint `verification:` entry may list `covers:`, the scenario ids its tests check.
- A scenario id is derived from the spec itself (capability, requirement, scenario), so no edit to a spec is needed.
- `appgraph trace` reads the specs and a blueprint and reports scenarios with no test, ids that match no scenario, and tests that cover none.
- `appgraph validate` can run the same check when given the specs folder.
- Existing blueprints without `covers:` keep validating and building unchanged.

## Capabilities

### New Capabilities
- `app-graph/scenario-trace`: linking spec scenarios to the blueprint nodes whose tests check them, and reporting the gaps.

### Modified Capabilities

## Impact

- `src/appgraph`: a new trace module, the `appgraph trace` command, an option on `appgraph validate`, and the drift comparison of `verification:` entries.
- `docs/DEV/BUILD/open-app-spec.md`, the command table in `CLAUDE.md`.
- `apps/todo-sql/blueprint/mobile/` gets `covers:` on one capability as the first real use.
- Later changes (`app-graph__add-tasks-graph` and the two after it) build on this one.
