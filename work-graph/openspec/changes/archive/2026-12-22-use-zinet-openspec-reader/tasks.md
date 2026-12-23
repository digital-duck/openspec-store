# Tasks

Needs zinet 0.4.0 (change `add-openspec-reader`).

## 1. Shared reader

- [x] 1.1 Save the node and edge output of the OpenSpec fixtures as a test expectation; verify it passes before any change
- [x] 1.2 Require `zinet>=0.4.0` and switch `p_openspec` to its reader; the expectation and existing tests pass unchanged

## 2. Graph file detection

- [x] 2.1 Add failing tests for a zinet graph and a GraphLang graph side by side; then skip zinet graphs in `p_graflang`; tests pass
