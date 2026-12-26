## Why

The store now holds specs and changes for eight repos (22 capabilities, 80 requirements, 158 scenarios, 23 changes), and finding
"where did we say what happens on malformed YAML?" means grepping markdown. `work-graph` can now turn the store into a graph
(`work-graph__add-openspec-area-pack`), but nothing lets a person search it. Plain keyword search ranks the right requirement 9th
of 200 behind tasks and archived deltas, so a UI needs sensible defaults, not just a search box.

## What Changes

- Add a Streamlit page to the openspec-store repo, started with `openspec-store ui`, that searches the store's knowledge graph.
- Add one fused ranking over three searches: keyword and semantic (both from `workgraph.query`) and typo-tolerant fuzzy
  (new, in openspec-store).
- Default results to capabilities, requirements and scenarios; a switch adds the history (changes, deltas, tasks, designs).
- Filter by repo, capability and change status (durable, active, archived).
- Show a selected result's neighbours: its requirements and scenarios, the tests linked to it, and the changes that touched it.
- Build the graph on demand with `workgraph` from the store folder and rebuild when the store has changed; read-only throughout.
- New optional extra `openspec-store[ui]` (streamlit, workgraph). The base install keeps only `click`.

Out of scope: editing specs from the UI, a visual graph canvas (work-graph's own `workgraph ui` has one), authentication, and
indexing code beyond what the `openspec` pack already links.

## Capabilities

### New Capabilities
- `openspec-store/search-ui`: finding and reading store knowledge by keyword, fuzzy and semantic search with repo, capability and status filters.

### Modified Capabilities

## Impact

- `openspec-store` repo: new `src/openspec_store/search.py` (fusion and fuzzy), `src/openspec_store/ui/app.py`, a `ui` command in `cli.py`,
  `pyproject.toml` extra, tests, README section.
- Depends on `work-graph` with the `openspec` pack (commit `58b0a8c`) and on a local Ollama for real embeddings; without it the
  page falls back to lexical similarity and says so.
- No change to the store layout or to other repos.
