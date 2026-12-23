## 1. Search core (tests first, no streamlit)

- [x] 1.1 Add a tiny fixture store under `tests/fixtures/mini_store/` and a test that builds its graph with `workgraph` (skipped if workgraph is missing)
- [x] 1.2 Write tests for fuzzy search: typo hit, short-word no-hit, ratio threshold
- [x] 1.3 Implement `fuzzy_search` in `src/openspec_store/search.py`
- [x] 1.4 Write tests for reciprocal-rank fusion: agreement outranks single-ranker hits; a switched-off ranker contributes nothing
- [x] 1.5 Implement `fuse` and `search(docs, query, rankers, ...)` returning results with per-ranker ranks and the semantic note
- [x] 1.6 Write tests and implement `filter_hits`: default durable kinds, history on, repo, capability, status

## 2. Graph build and cache

- [x] 2.1 Implement `ensure_graph(store, code=[])`: stale check by mtime, build via the `workgraph` CLI, keep the last good graph on failure
- [x] 2.2 Test staleness and failure handling with a stub builder

## 3. Page and command

- [x] 3.1 Add the `ui` extra to `pyproject.toml` and the import check with the install hint
- [x] 3.2 Add `openspec-store ui [--code PATH ...] [--port N]` to `cli.py`; test the missing-dependency message
- [x] 3.3 Build `src/openspec_store/ui/app.py`: search box, ranker switches, filters, history switch, result list, build time and backend note
- [x] 3.4 Add the detail panel: text, path, scenarios, linked tests (inferred marked), changes that touched it
- [x] 3.5 Start the page on the real store with `streamlit run` and check the three search scenarios by hand

## 4. Docs

- [x] 4.1 README section: install, `openspec-store ui`, filters, what is searched
- [x] 4.2 Run `openspec validate openspec-store__add-search-ui --strict` and the repo tests
