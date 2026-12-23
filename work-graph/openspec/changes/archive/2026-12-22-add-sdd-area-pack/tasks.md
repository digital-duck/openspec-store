# Tasks

Start after `use-zinet-openspec-reader`.

## 1. Pack

- [x] 1.1 Update the pack tests to expect `sdd` and its stages (failing), then replace `areas/openspec.yaml` with `areas/sdd.yaml`; tests and `validate_pack("sdd")` pass
- [x] 1.2 Pick `sdd` for OpenSpec layouts in `sources.py`; the workspace test passes
- [x] 1.3 Add `openspec` to the legacy names; test the single warning and that `workgraph utils migrate` rewrites it
- [x] 1.4 Update docs that name the pack or its stages; verify with a search for `openspec` area references

## 2. Exploration notes

- [x] 2.1 Index `explore.md`; tests cover an explore-only change, a change without it, and no gap reported
- [x] 2.2 Check `openspec validate` on a change with `explore.md`; record the result in `design.md`

## 3. Integration

- [x] 3.1 Build the graph-store checkout and verify `graph-store ui` search still works
