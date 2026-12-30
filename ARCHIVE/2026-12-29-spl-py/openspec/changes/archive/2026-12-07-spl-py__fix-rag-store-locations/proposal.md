# Proposal

## Why

RAG is the critical piece for generating new recipes from plain text, yet both RAG stores are mislocated and the path is untested. `splc --rag` (on by default) silently returns no few-shot context because it checks a path that does not exist and imports a module that does not exist. The Code-RAG store used by `text2spl` is resolved relative to the current directory, so it differs per working directory. Index and UI code also depend on sibling checkouts (`../SPL20`, `../SPL30`) that may not exist. The text-to-recipe flow has no tests, which is why none of this was noticed.

## What Changes

- Both RAG stores live under `~/.spl` (user-level), resolved in one place, with an environment-variable and config override.
  - Recipe store: `~/.spl/rag/recipes` (replaces the git-tracked `spl3/rag/.chroma`, which is removed from git and rebuilt by the indexer).
  - Code-RAG store: `~/.spl/rag/code` by default instead of the current-directory-relative `.spl/code_rag`.
- `splc --rag` reads the recipe store through the same resolver, imports the retrieval module correctly, and reports a missing or empty store visibly instead of silently returning nothing.
- The recipe indexer reads this repo's `cookbook/cookbook_catalog.json`, not `../SPL20/...`.
- The Streamlit RAG bridges use the shared resolver and this repo instead of `../SPL30`.
- Remove the dead `SPL20` fall-through from `spl3/__init__.py` and the legacy `SPL20` branch in `spl3/adapters/__init__.py` (in-repo `spl/adapters` fall-through stays, made explicit); fix `spl3.__version__`; rename the stale `SPL20`/`SPL30` names and headers.
- Add the first tests for the retrieval path: the resolver, indexer, `splc` retrieval, and `text2spl` with Code-RAG on a small fixture store (no LLM).
- **BREAKING (local state):** existing recipe and Code-RAG stores in the old locations are not migrated. Users re-run the indexer / `spl3 code-rag seed` once.
- Out of scope: improving retrieval quality, changing embedding models, CI (`add-ci`), splitting the CLI.

## Capabilities

### New Capabilities
- `spl-py/rag-stores`: where the recipe and Code-RAG stores live, how they are resolved and overridden, how `splc` and `text2spl` use them, and how missing or empty stores are reported.
- `spl-py/package-layout`: `spl3` resolves code only from this repository's packages (never sibling checkouts) and reports its real version.

### Modified Capabilities

## Impact

- Code: `spl3/splc/cli.py`, `spl3/rag/search.py`, `spl3/rag/index_recipes.py`, `spl3/code_rag.py`, `spl/code_rag.py`, `spl/config.py`, `spl3/cli.py` (`code-rag` options), `spl/ui/streamlit/*_bridge.py` and pages, `spl3/__init__.py`, `spl3/adapters/__init__.py`, `spl3/adapters/liquid.py`.
- Git: remove tracked `spl3/rag/.chroma/*`; ignore it.
- Docs: `CLAUDE.md` (shadowing paragraph), `docs/GUIDE/USER-GUIDE.md` and `spl3/_skill/SKILL.md` where they mention RAG paths or the indexer.
- Tests: new `tests/test_rag_stores.py` and additions to `tests/test_text2spl.py`.
