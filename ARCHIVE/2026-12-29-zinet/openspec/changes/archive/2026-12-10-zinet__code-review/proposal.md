# Proposal

## Why

An audit of zinet's format core (`schema`, `io`, `validator`, `formats`, `dag`, `transforms`, and the CLI's error handling) found
defects where the code disagrees with its own documentation: the CLI prints a traceback on malformed YAML instead of exiting 2,
`zinet validate` can never report `duplicate_id` for a file, a file reached twice through imports is wrongly called a duplicate,
and a dump/load round trip does not return an equal graph although the specification promises it. Other ZiNets repos (SPL,
ConceptBook, graph-code, GraphLang, work-graph, Solver) depend on this behaviour, so it should be fixed deliberately and recorded.

## What Changes

- Malformed YAML is reported as a load error naming the file (CLI exit 2) instead of an uncaught `yaml.YAMLError`. (F1)
- A duplicate id inside a single file is no longer a load error; it reaches `validate`, which reports `duplicate_id` (exit 1).
  A duplicate id across different files stays a load error. **BREAKING** for callers that relied on `load_graph` raising. (F2)
- A file reached more than once through imports (diamond imports) is merged once, matched by resolved path. (F3)
- `version: 1.0` written without quotes is accepted as `"1.0"`; a bare layer key such as `primitives:` is an empty list. (F4)
- Dumping a graph keeps YAML-native `meta` values (such as dates) so that load, dump, load gives an equal graph. (F5)
- A top-level value that is not a mapping (`[]`, `0`, `''`) is rejected; only an empty file is an empty graph. (F6)
- Load errors no longer echo input values from the files they came from. Import paths stay unrestricted (out of scope). (F7)
- `validate` warns on a repeated entry in `deps` (`duplicate_dep`). The specification stops saying applications may depend on any
  layer, matching rule V4. (F8)
- Documentation fixes: CLAUDE.md's optional-check names, and the version named in `docs/SPECIFICATION.md`. (F9)
- Tests for every item above; CHANGELOG entry and version bump; regenerated `schemas/graph.schema.json` if `schema.py` changes.

Out of scope: `prettify`, `roundtrip`, `render`, `algorithms`, and `vis` (later audits), and restricting import paths.

## Capabilities

### New Capabilities
- `zinet/graph-loading`: how a graph file becomes a `Graph` and back: parsing and error reporting, import resolution and merging,
  tolerated YAML spellings, round-trip fidelity, and the split between load errors and `validate` issues.

### Modified Capabilities
<!-- None: the store has no existing specs. -->

## Impact

- Code in the zinet repo: `src/zinet/io.py`, `src/zinet/schema.py` (null layers), `src/zinet/validator.py`, `src/zinet/cli.py`
  (exit-code mapping), `docs/SPECIFICATION.md`, `CLAUDE.md`, `CHANGELOG.md`, `pyproject.toml` and `src/zinet/__init__.py` (version).
- New tests under `tests/` (`test_io.py`, `test_validator.py`, `test_cli.py`, `test_schema.py` as needed).
- Sibling repos that call `load_graph`: duplicate-id handling and diamond imports change, so they should be told in the CHANGELOG.
- The characterization goldens are not touched.
