# Tasks

Needs zinet 0.4.0 (change `add-openspec-reader`). `cli.py` had uncommitted `register`/`registry` work when this was planned; settle it first.

## 1. Command

- [x] 1.1 Require `zinet>=0.4.0`; verify a fresh install on Python 3.10 and that existing tests pass
- [x] 1.2 Implement repo resolution (store id, path, pointer repo, no root); tests stub the `openspec` calls
- [x] 1.3 Add `openspec-store roadmap --repo [--print-path]` with atomic writing; CLI tests cover success, invalid plan keeping the old file, and no write with `--print-path`
- [x] 1.4 Document the command in `openspec_store/README.md`; verify the example runs

## 2. Integration

- [x] 2.1 Run for store `ui` and for the `openspec-ui` path; verify one identical file, `zinet validate` passes and task counts match `openspec list --store ui --json`
