# Design

## Context

Blueprint `verification:` is a top-level list of dicts (`node`, `backend`, `tests`, `needs`, sometimes `tool`/`checks`); the loader passes it through as-is, so a new key needs no loader change. `graph_lib.py` compares these entries for drift by a fixed key set, and `build/blueprint.py` reads `tests` and `needs`. Specs are read from the graph-store folder (`openspec/specs/<repo>/<capability>/spec.md`) or from a change's `specs/` folder (delta files). See proposal.md for why.

## Goals / Non-Goals

**Goals:**
- A link from scenario to node that survives a rebuild and costs nothing in the spec files.
- Loud failure when a link goes stale.

**Non-Goals:**
- Proving that a test really exercises the scenario; the link is a claim a reviewer reads.
- Editing specs or generating them.
- Per-test granularity: the link is to a verification entry, not to a test function.

## Decisions

- **Ids are derived, not written.** Slugging capability, requirement and scenario headings means specs keep OpenSpec's own format and need no markers. The cost is that a rename breaks links; that is made loud by treating unknown ids as errors. Alternative: an explicit `[id]` suffix in each heading. Rejected for now because it touches every spec and OpenSpec's validator may count it as part of the name.
- **`covers:` on the verification entry, not on the node.** Tests are attached to entries (`tests:`, `needs:`), so the claim sits next to the proof. A node with several test files gets several entries or one entry with all the ids.
- **Scope is explicit.** The spec folder holds every repo's capabilities; checking all would drown the report. `--capability` or a top-level `capabilities:` in the blueprint names the scope, and a missing scope is an error.
- **A new `trace.py`, no LLM, no I/O in the core.** A function takes parsed scenarios and a `GraphDomain` and returns a report; the CLI does the file reading. This follows `graph_lib.py`'s split and keeps the library model-free.
- **Spec parsing is line-based.** `## ADDED/MODIFIED Requirements`, `### Requirement: name` and `#### Scenario: name` headings are enough; `REMOVED` requirements are skipped. Delta files and main specs have the same headings, so one parser serves both.
- **Drift:** `covers` joins the key set that the verification drift compares, so a change in coverage shows in `appgraph drift`.

## Risks / Trade-offs

- A renamed requirement breaks every id under it → unknown ids exit non-zero, and the report shows the old id and its node, so the fix is mechanical.
- Coverage claims can be wrong or stale → out of scope here; the later archive gate (`app-graph__add-archive-gate`) checks that the tests exist and pass.
- Long ids are tedious to type → the report can print the ids of uncovered scenarios in paste-ready form.
