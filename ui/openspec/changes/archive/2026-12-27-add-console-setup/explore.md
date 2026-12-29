# Exploration: setting up stores and repos from the Console (2026-12-27)

The owner's question: can a repo be registered, and a store be set up, from the Settings page, so that someone new is productive without the command line?

## What the code says today

| Fact | Where | Why it matters |
|---|---|---|
| `openspec-store register` takes a folder or git URL, a target checkout and `--dry-run` | the tooling | The Console needs a form and a route, not its own registration logic |
| `register` moves local specs and changes into the store and replaces the repo's `config.yaml`; it has no rollback | the tooling | A preview comes first, and never while a turn works in that repo |
| For a URL that is not cloned, the dry run can only say where it would clone | the tooling | The page must not promise more |
| `register` exits 1 when only the last validation failed, after registering | the tooling | Exit code alone does not say whether it worked |
| Engine calls to the command stop after 60 s, page calls after 15 s | `roadmap.py`, `client.py` | A clone can take longer |
| Checkouts come only from `OPENSPEC_UI_STORE_DIR`, read when the engine starts | `config.py` | A store made on the page would need a restart |
| Settings "SHALL NOT accept program paths, addresses or keys" | `app-settings` spec | Needs an explicit exception |
| A folder gives one shared checkout, a URL gives each change its own worktree | `worktrees.py` | The form says so |
| 29 of the owner's 37 stores have no code location on this machine | `openspec-store locations` | The same form fixes that |

## Flow

```
1. Store                          2. Repos                    3. Work
(*) Create  ~/openspec/my-store   folder or git URL           Board, Console, chat
( ) Connect one I have       -->  into store [pick]      -->
    GitHub backup (optional)      preview, then register
[ ] Optional: openspec-store examples, openspec-console source
```

## Decided with the owner

- A new user's store is `my-store` or a name they choose, and private. They create the GitHub repo that backs it up.
- Cloning `openspec-store` and `openspec-console` is optional. Nobody is made to take the author's repos (zinet, graflang and so on).
- Use Streamlit fragments so the page does not rerun as a whole.
- This is separate from `add-hosted-console`, whose pages and routes do not change.
