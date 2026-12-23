## Context

`work-graph` already has a Streamlit app (`workgraph ui`: overview, search, browse, gaps, map). It is generic: it lists every kind
and has no fuzzy search, no repo or status filters, and it ranks tasks and archived deltas beside requirements. The `openspec`
pack gives each node `repo`, `archived` and `change` attributes and ids like `zinet/graph-loading#slug`, which is what the
filters need. openspec-store is the only repo that knows what a "store" is, so the page belongs there.

## Goals / Non-Goals

**Goals:** find a requirement or scenario in seconds across all repos; read it with its tests and history; reuse `workgraph.query`.
**Non-Goals:** editing, a graph canvas, auth, hosting, search over code.

## Decisions

1. **Lives in openspec-store, imports work-graph.** `src/openspec_store/ui/app.py` imports `workgraph.query`; no search code is copied.
   Alternative: extend `workgraph ui` with a store mode. Rejected: it would put store naming rules and status filters into a
   generic tool.
2. **Optional extra.** `openspec-store[ui]` adds streamlit and workgraph; the base wheel stays `click` only so `install-skill` stays light.
   `openspec-store ui` checks imports first and prints the install hint.
3. **Fusion is reciprocal rank (k=60).** Keyword scores, fuzzy ratios and cosine similarities are not comparable; ranks are.
   Each ranker contributes `1/(60+rank)` and the user can switch each off. Alternative: weighted score sum. Rejected: needs tuning per ranker.
4. **Fuzzy lives in openspec-store (`search.py`), stdlib only.** Per query word, best `difflib.SequenceMatcher` ratio against the
   document's label/id/summary tokens, accepted at >= 0.8 and only for words of 4+ letters. Pure functions, tested without
   streamlit. Candidate to move into `workgraph.query` later.
5. **Defaults hide history.** Filter to kinds capability, requirement, scenario unless "include history" is on. This is the fix
   for requirement-9th-of-200. Doc ids are filtered after ranking from the fused list over all docs, so toggling is instant.
6. **Graph cache.** Built into the user cache dir as `graph.json` by `workgraph.pipeline` with `--src <store>`; stale when any
   `openspec/**/*.md` mtime exceeds it. Code repos are not part of the default build (fast, no tree-sitter), with `--code PATH`
   (repeatable) to add them for test links.
7. **Node attributes read from the graph, not from `Doc`.** `Doc` has no `extra`; the page keeps `M` and looks up `repo`,
   `archived`, `change` by id.
8. **Embeddings cache.** `workgraph.query` already caches embeddings by text, so repeat searches are one query embedding.

## Risks / Trade-offs

- **Fuzzy false positives** on short words. Mitigated by the 4-letter and 0.8 thresholds; tests pin them.
- **Semantic cost on first run**: ~480 documents embedded once via Ollama. Mitigated by the cache and a progress message.
- **work-graph API drift**: the page uses `build_docs`, `keyword_search`, `semantic_search`, `neighbors`, `load_graph`. A smoke
  test over the fixture store in work-graph's tests (copied here as a tiny store) catches a break.

## Open Questions

- Does the build go through the `workgraph` CLI (subprocess, stable) or `workgraph.pipeline` (in-process, faster feedback)?
  Default to the CLI until the pipeline API is declared public.

## Findings from applying

- **Fusion dilutes semantic hits.** On the real store, "what happens when the yaml is broken" puts the scenario "Malformed YAML" 8th
  (13th for the longer "...or not parseable") among durable results, where semantic ranking alone put it first. Keyword and fuzzy
  rank scenarios that merely contain the word "yaml" above it. Still inside the top 15, so the spec scenario holds, but a ranker
  weight (or semantic-first for long natural-language queries) is the obvious next tuning step.
- **Ranks are over all documents.** Fusion runs over every node and filters afterwards, so the rank numbers shown (for example
  `key#41`) count history nodes that the default view hides. Toggling history stays instant because the search is cached.
- **Inferred test links need code repos.** A store-only graph has no test links; they appear only with `--code`. Not exercised
  against the real store here; covered by work-graph's own tests.
- **Row selection verified with Streamlit's `AppTest`**, not in a real browser. The server starts and answers its health check.
