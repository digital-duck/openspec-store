## 1. Investigate

- [x] 1.1 Find which embedder `spl3/rag/search.py`, `index_recipes.py` and `code_rag` use, and whether it runs offline; record the answer in design.md
- [x] 1.2 Reproduce the `splc --rag` silent failure (`--verbose`) and record it before changing code

## 2. Resolver

- [x] 2.1 Add the store-location resolver to `spl/config.py` (option, config key, `SPL_RAG_HOME`, default under `~/.spl/rag`)
- [x] 2.2 Change the `code_rag.storage_dir` default and the `spl3 code-rag` `--storage-dir` defaults to use it

## 3. Recipe store and splc

- [x] 3.1 Make `spl3/rag/search.py` and `index_recipes.py` use the resolver; default the catalog to this repo's `cookbook/cookbook_catalog.json`
- [x] 3.2 Fix `splc` retrieval: import `spl3.rag.search` directly, drop the `sys.path` hack, use the resolver, and warn visibly when the store is missing or empty
- [x] 3.3 Warn visibly in `text2spl` when Code-RAG is enabled but empty, naming the seed command
- [x] 3.4 Wire Code-RAG into `spl3 text2spl` (`spl3/cli.py`), which currently builds `Text2SPL` without a store, honoring `code_rag.enabled` and a `--code-rag/--no-code-rag` flag (added during apply: required by the text2spl retrieval requirement)
- [x] 3.5 `git rm --cached` `spl3/rag/.chroma`, add it to `.gitignore`

## 4. Sibling coupling

- [x] 4.1 Remove the `SPL20` fall-through in `spl3/__init__.py` and the legacy branch in `spl3/adapters/__init__.py`; make `spl3.__version__` the installed version
- [x] 4.2 Point the Streamlit bridges and pages at this repo and the resolver instead of `../SPL30`
- [x] 4.3 Rename stale `SPL20`/`SPL30` names and the `liquid.py` HTTP headers

## 5. Tests and docs

- [x] 5.1 `tests/test_rag_stores.py`: resolver precedence, working-directory independence, indexer on a fixture catalog, `splc` retrieval from a fixture store, missing/empty store warnings
- [x] 5.2 `tests/test_text2spl.py`: retrieved pairs appear in the prompt when the store is seeded; static examples used when empty
- [x] 5.3 Test that no `spl3` module resolves outside this repo and `spl3.__version__` matches the installed version
- [x] 5.4 Update `CLAUDE.md`, `docs/GUIDE/USER-GUIDE.md` and `spl3/_skill/SKILL.md` for the new locations and indexing command

## 6. Verify

- [x] 6.1 Full `pytest` in `spl123`: zero failures
- [x] 6.2 Manually index the real catalog into `~/.spl/rag/recipes` and run `splc --rag --verbose` once to see retrieved examples
- [x] 6.3 Run `openspec validate spl-py__fix-rag-store-locations`
