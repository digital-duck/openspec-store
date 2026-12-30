# Proposal

## Why

A review of work-graph found small, real problems and a spec gap. A degraded build can hide its cause: when GraphLang
cannot be read, `processors.py` quietly treats every error code as undefined, so a user sees "undefined error code"
gaps with no hint that the shipped catalogue was never loaded. `cli.py` has grown to one 700-line file holding every
command group. And none of the repo's behaviour is captured as specs, so changes to the pipeline, gap rules and area
packs have nothing to be checked against.

## What Changes

- A degraded input that today falls back silently now says so: the unreadable GraphLang error catalogue becomes a
  build warning, and a YAML/JSON comparison that fails tells the user why in the stale-file note.
- `cli.py` is split into a `workgraph.cli` package, one module per command group. `workgraph.cli:main` and every
  command's name, options and output stay the same.
- First specs for the build pipeline, gap analysis and area packs, written from the code as it behaves today.
- A coverage pass over `src/workgraph`, then tests for the modules it shows as untested.

Out of scope: the `examples/senior-watcher` demo and its four failing tests (left alone by decision), new commands,
and any change to graph or `graph.json` format.

## Capabilities

### New Capabilities
- `work-graph/build-pipeline`: how a workspace becomes a tagged, linked knowledge graph, and how problems found on the way are reported as warnings.
- `work-graph/gap-analysis`: how an area pack's expectations are evaluated against the graph to produce gaps.
- `work-graph/area-packs`: how area packs are named, loaded and validated, including legacy names and user overrides.

### Modified Capabilities

None. The `build-pipeline` requirement about degraded inputs is new behaviour in a new capability.

## Impact

- Code: `src/workgraph/processors.py`, `src/workgraph/refs.py`, and `src/workgraph/cli.py` (becomes `src/workgraph/cli/`).
- Packaging: `workgraph.cli:main` entry point must keep resolving; `pyproject.toml` needs no change if the package keeps `main`.
- Tests: new tests for the warnings and for any module the coverage pass flags; existing tests must pass unchanged
  except the four `senior-watcher` ones, which already fail.
- Docs: `CLAUDE.md` mentions `cli.py`; update it when the split lands.
