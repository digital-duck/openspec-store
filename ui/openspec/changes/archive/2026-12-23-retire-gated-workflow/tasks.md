# Tasks

Start after `add-agent-console` is archived.

## 1. Remove

- [x] 1.1 Build the app from the repository and settings without `Engine`, keeping `serve --demo` for the chat; verify the chat, Chat Log and roadmap tests pass
- [x] 1.2 Remove the run and gate routes, CLI commands and client methods; verify with `openspec-ui --help` and a test that `/runs` returns 404
- [x] 1.3 Remove the gate engine, audit writer, review helpers, per-run worktree code, test runner and unused runner modules with their tests; verify nothing imports them and the remaining tests pass
- [x] 1.4 Remove the target repo and test command settings; keep `OPENSPEC_UI_WORKTREE_DIR` and change its default to `~/openspec/worktree`, where `graph-store` clones; verify with the config tests

## 2. Describe

- [x] 2.1 Rewrite README and remove `docs/DEV/demo-script.md`; verify by running the README steps as written
- [x] 2.2 Rewrite the context and rules of the `ui` store's `openspec/config.yaml` to drop mandatory checkpoints; verify `openspec instructions proposal` shows the new context

## 3. Check

- [x] 3.1 In a real browser on a registered repo, run one chat turn with a permission prompt and open it in the Chat Log
