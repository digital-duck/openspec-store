# Proposal

## Why

The console shows one agent run at a time, not where the repo stands against its plan. A Roadmap page lets the developer see milestone progress, what is left, and what is optional, to decide what to work on or cut.

## What Changes

- Add engine routes to list selectable repos, read a repo's roadmap, and refresh it by running `graph-store roadmap` (change `add-roadmap-command` in the `graph-store` store).
- Add a "Roadmap" page to the Streamlit app: repo picker (registered stores or a local path), Refresh button, milestones, specs and unassigned changes.
- A Snapshot button with a name box saves a named, dated copy of the roadmap (`graph-store roadmap --snapshot`, change `add-roadmap-snapshot`).
- The page's controls sit in the sidebar, with Milestones, Specs and Changes views. Specs and Changes show a list beside the selected item's `.md` documents.
- The app gets page navigation; the review console becomes one page and behaves as before.

**Out of scope:** editing `milestones.yaml` or any artifact from the UI; graph drawing; charts; browsing or comparing snapshots; exports or sharing (PM-facing exports stay out of scope for v1; this page is the developer's own view); committing the roadmap file; multi-user.

**Checkpoints touched:** none. No gate, decision file or database schema changes.

## Capabilities

### New Capabilities
- `roadmap-api`: engine routes that list repos, return a roadmap and refresh it.
- `roadmap-page`: the console page that presents a repo's roadmap.

### Modified Capabilities

## Impact

- New dependency `zinet>=0.4.0` to load the roadmap file (`openspec/roadmap.graph.yaml`).
- `api.py`, a new engine module wrapping the `graph-store` command, `ui/app.py`, `ui/client.py`, new page modules, README.
- Runtime dependency on the `graph-store` CLI with the `roadmap` command; without it only this page is affected.
- Depends on `add-openspec-reader` (`zinet` store), `add-roadmap-command` and `add-roadmap-snapshot`. Builds on the console from `add-review-console`, which is complete but not archived; archive it first.
