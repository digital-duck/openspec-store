## Context

`setup.py` already previews and runs `openspec-store register` as a background job, with one job at a time, a check that the values were previewed, a refusal while a turn runs in the repo, and a list of the user's own checkouts (`_mine`). `move` has the same shape (a `--dry-run` that reports, then the real run), so the page and engine follow the registration code.

## Decisions

- **Reuse the setup job machinery.** `preview_move(source_store, repo, target_store)` runs `openspec-store move <repo> --from <src> --to <dst> --dry-run` and returns its text plus a `blocked` flag (non-zero exit); `move(...)` repeats the check, requires the previewed values, refuses while a turn runs in the repo's folder, then runs the command as job `move`. Routes: `POST /setup/move/preview` and `POST /setup/move`.
- **`--force` is a toggle.** Off by default and part of the previewed values (changing it needs a new preview), so the user always sees what is let through. The engine passes `--force` to both the dry run and the move. It is reset after a move. The command ignores it for a private target.
- **Fields.** Source store (own stores only), Repo (the repos listed under that store, from the engine's repo list), Target store (own stores except the source). The page keeps the form in `st.form` like registration and shows the preview with `st.code`; the Move button appears only for an unblocked preview.
- **After the move.** The engine refreshes its store listing (`roadmaps.stores(fresh=True)`), checks the repo is now listed under the target, and returns the two checkouts to commit, target first, mirroring registration's `commit` list.
- **Dependency.** The call needs the `openspec-store` release that has `move`. Until it exists the engine reports that the installed `openspec-store` has no `move` command (the job's own error); the dependency floor is raised when that release is made, not in this change.

## Risks / Trade-offs

- A preview that passes can go stale before the move; the command repeats its checks, so a changed store is refused at the move.
- Only one setup job runs at a time, so a long move blocks other setup steps; moves are quick (a copy and two commits).
