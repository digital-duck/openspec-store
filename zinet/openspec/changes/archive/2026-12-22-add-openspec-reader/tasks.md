# Tasks

## 1. Reader

- [x] 1.1 Add a fixture OpenSpec root (published, draft, modified, complete, archived, proposal-only, explore-only, `<repo>__` names, a store id) with failing tests; verify with pytest
- [x] 1.2 Move the parsing from work-graph's `openspec_graph.py` into `zinet/openspec/reader.py`, returning plain data; reader tests pass

## 2. Roadmap

- [x] 2.1 Parse and validate `milestones.yaml`; tests cover missing file, planned item, duplicates and bad size
- [x] 2.2 Compute states, progress and size totals; tests cover complete-not-archived and optional items
- [x] 2.3 Build the graph and its text; tests verify `validate` has no errors, `render` works and two builds are identical
- [x] 2.4 Load a roadmap file as plain data; test a round trip including a planned item

## 3. Release

- [x] 3.1 Document the reader, `milestones.yaml` and the mapping in README and `docs/`; verify the examples run
- [x] 3.2 Set version 0.4.0 and verify the full test suite passes on Python 3.10

## Workflow follow-up

- Publish 0.4.0 to PyPI before consumers require it outside this machine.
