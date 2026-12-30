## Context

Findings (verified by reading code, 2026-12-07; not yet run end to end):
- Recipe store: `spl3/rag/search.py` and `index_recipes.py` use `Path(__file__).parent / ".chroma"` (git-tracked, 2.8 MB, indexed 2026-04-19, not shipped in package data). `spl3/splc/cli.py` instead checks `<repo>/spl/rag/.chroma` and imports `rag.search` after adding `<repo>/spl` to `sys.path`; neither exists, so `--rag` (default on) silently yields nothing.
- Code-RAG store: `.spl/code_rag` relative to the current directory (config `code_rag.storage_dir`, CLI `--storage-dir`), not built on this machine.
- `index_recipes.py` reads `../SPL20/cookbook/cookbook_catalog.json`; the Streamlit bridges use `../SPL30/spl`, which does not exist here.
- `spl3.__path__` includes `../SPL20/spl` (live on the author's machine); no import resolves through it and the suite passes identically without it.
- Config home already exists: `spl/config.py` defines `SPL_HOME = ~/.spl`.

## Goals / Non-Goals

**Goals:** one resolver for RAG store locations under `~/.spl`; `splc --rag` and `text2spl` actually retrieve; visible failures; first tests for text-to-recipe retrieval; no sibling-checkout coupling.
**Non-Goals:** retrieval quality, embedding model changes, a migration tool for old stores, CI, CLI split.

## Decisions

- **Resolver in `spl/config.py`** (next to `SPL_HOME`), e.g. `rag_home()`, `recipe_store_dir()`, `code_store_dir()`. Precedence: explicit option, then config key, then `SPL_RAG_HOME`, then `~/.spl/rag/{recipes,code}`. All callers (`search.py`, `index_recipes.py`, `splc`, `code_rag`, `code-rag` CLI, Streamlit bridges) use it. Rationale: the bug exists because three places each computed their own path.
- **Recipe store leaves git.** `git rm --cached` the tracked `.chroma` files and ignore them; the indexer rebuilds it. Rationale: a committed binary index goes stale as recipes change, and it was never in package data, so installed users never had it anyway. Trade-off: first use needs one indexing step; the missing-store warning names the command.
- **No migration of old stores.** Re-index / re-seed once. Rationale: the old recipe index is stale, and the Code-RAG store does not exist on the author's machine; avoids migration code.
- **Config default for `code_rag.storage_dir`** changes from `.spl/code_rag` to `~/.spl/rag/code` (expanded). The `spl3 code-rag --storage-dir` default becomes the resolver's value rather than a literal relative path. Users with an explicit config value keep it.
- **Config precedence detail:** `code_rag.storage_dir` in `DEFAULTS` becomes empty (unset). A stored value equal to the old default `.spl/code_rag` is treated as unset (older `save_config` calls persisted it); any other value is honored with `~` expanded. The author's config already has `~/.spl/code_rag`, which `CodeRAGStore` previously would have created as a literal `./~` directory because it never expanded `~`.
- **`spl3 text2spl` never used Code-RAG** (found in apply): it constructs `Text2SPL(adapter=llm)` with no store; only the legacy `spl text2spl` wires it. Wire it the same way, gated by config and a flag.
- **Fix `splc` import, do not path-hack.** Import `spl3.rag.search` directly and drop the `sys.path.insert`. Pass the store dir through the resolver rather than a module-level constant.
- **Loud degradation.** Missing or empty store: print a one-line warning with the path and the build command (`python -m spl3.rag.index_recipes` for recipes, `spl3 code-rag seed` for Code-RAG), then continue without retrieval. Do not make it an error: `--rag` is default-on and must not break users who never indexed.
- **Indexer catalog default** is `<repo>/cookbook/cookbook_catalog.json`; add `--catalog` if not already present.
- **`SPL20` fall-through:** delete from `spl3/__init__.py`. In `spl3/adapters/__init__.py` keep extending `__path__` with this repo's `spl/adapters` and delete the legacy `SPL20` branch. Alternative considered: replace the extension with explicit re-exports of `base` and `echo`; deferred as it widens scope. Update the matching paragraph in `CLAUDE.md`.
- **Version:** read it from package metadata as `spl/__init__.py` already does.
- **Tests without an LLM.** Use a temp `SPL_RAG_HOME` and a tiny fixture catalog with 2-3 recipes. The embedding backend must also be offline: first check what `dd-embed` provides here; if embeddings need a model download, inject a deterministic fake embedder in tests. This is the main technical unknown (see Open Questions).

## Risks / Trade-offs

- Existing users lose retrieval until they re-index: mitigated by the visible warning. This is a behavior change for local state, marked BREAKING in the proposal.
- Moving the Code-RAG default changes where `auto_capture` writes: previously per-directory, now shared. Intended, but pairs captured from different projects will mix.
- Embedding-dependent tests can be slow or flaky: use the fake embedder and mark any real-model test as skipped when the model is absent.
- Streamlit pages are not covered by tests; changes there are kept minimal (resolver import and root path) and checked by import only.

## Open Questions

- ~~Which embedder?~~ Answered in apply (task 1.1): the recipe store uses Ollama `nomic-embed-text` (`dd_embed.get_adapter("ollama", ...)` in `search.py` and `index_recipes.py`); Code-RAG uses `sentence_transformers` `all-MiniLM-L6-v2` (`_EMBED_PROVIDER`/`_EMBED_MODEL` in `code_rag.py`). Both need a model that is not guaranteed offline, so tests monkeypatch `dd_embed.get_adapter` with a deterministic fake. Both models are available on the author's machine for the manual run (task 6.2).
- Reproduced (task 1.2): `splc._fetch_rag_examples(..., verbose=True)` reports `RAG store not found` at `<repo>/spl/rag/.chroma` and returns `""`; with `verbose=False` it prints nothing.
- Should the Streamlit pages keep their own `SPL30_ROOT` notion at all, or take this repo's root? Assumed the latter.
- Should the indexer become a first-class command (`spl3 rag index`) instead of `python -m spl3.rag.index_recipes`? Assumed no for this change.
