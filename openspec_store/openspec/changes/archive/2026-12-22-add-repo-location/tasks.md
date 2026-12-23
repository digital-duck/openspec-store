# Tasks

## 1. Locations

- [x] 1.1 Add reading and writing of `repo.locations.yaml` and ignore it in git; tests cover missing file, round trip and a moved folder
- [x] 1.2 Record the location in `register`, including an already registered repo; tests cover both and `--dry-run`
- [x] 1.3 Add the listing command with `--json`; tests cover the tooling store, a missing location and no writes

## 2. URLs

- [x] 2.1 Clone a URL into `OPENSPEC_UI_WORKTREE_DIR` (or its default) before registering; tests use a local bare repo and a temporary folder, and cover the set and default folder, reuse, a taken folder, a failed clone and credentials in the URL
- [x] 2.2 Document both forms and the listing in README; run the documented commands on a throwaway checkout
