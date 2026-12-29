---
name: openspec-store
description: How to add OpenSpec changes and specs for a repo to the openspec-store stores, one per repo (zinet, app-graph, graflang, work-graph, book-graph, data-graph, cve-coder). Use whenever you explore, propose, apply, archive or NAME an OpenSpec change or capability in a repo whose openspec/config.yaml has a `store:` line naming its openspec-store store (`store: <repo>`), when adding a new repo to the store, or when the user says "openspec-store" or "add a change to the store". Use it together with the openspec-* skills; it supplies the naming and commit rules they do not know.
allowed-tools: Bash(openspec:*), Bash(git:*)
compatibility: Requires openspec CLI 2.3+ and the openspec-store stores registered on this machine (`openspec store list`).
---

openspec-store is one git repo (`~/openspec/openspec-store`, remote `git@github.com:digital-duck/openspec-store.git`) holding the OpenSpec
specs and changes of several code repos. Each repo has its own store: a folder `~/openspec/openspec-store/<repo>/` that is an OpenSpec
root (`<repo>/openspec/{config.yaml,specs,changes}`), registered under the id `<repo>`. Its README is the source of truth for the repo table and the naming rules; read it if
anything here seems out of date.

## 1. Before you write anything

1. Confirm the repo uses the store: `grep '^store:' openspec/config.yaml` prints `store: <repo>`, and `openspec context` says
   `Using OpenSpec root: <repo>`. If not, stop: the repo is not integrated (see "Adding a repo").
2. Your repo name `<repo>` is the store id in that `store:` line (it can differ from the directory name: the `SPL.py` directory is
   `spl-py`). It must be an entry in `store.registry.yaml` (the README table is generated from it).
3. Look at the store checkout: `git -C ~/openspec/openspec-store status -sb`. Pull (`git pull --ff-only`) when it is behind and clean.
   If it has uncommitted changes you did not make (another session may be working), tell the user before writing.
4. `openspec list` from the repo shows only that repo's store. To work on the store's files by hand, `cd ~/openspec/openspec-store/<repo>`
   first: `openspec` acts on the root of the folder you are in.

## 2. Naming (one store per repo, so no repo prefix in names)

| Thing | Format | Example |
|---|---|---|
| Change | `<kebab-change>` | `fix-parser-errors` |
| Archived change | `<date>-<kebab-change>` (the CLI adds the date) | `2026-12-10-code-review` |
| Capability | `<capability>`, kebab-case, in the repo's store | `graph-loading` (in the `zinet` store) |

- Do NOT put the repo in a name: the store is the repo's namespace. Older changes still named `<repo>__<change>` keep their names (never rename
  them; commits and docs cite them), and both forms work. A new change in an existing prefixed family still gets the plain name.
- A capability describes durable behaviour (`mobile-auth`), not the work in a change. A contract shared by several repos has no
  home in the per-repo layout; ask the user before creating one.
- There is no `<repo>/` level under `specs/`. In a proposal's Capabilities section and in delta files use `specs/<capability>/spec.md`.
  To modify an existing capability, use its exact existing name under the store's `openspec/specs/`.

## 3. Adding a change

Run the usual openspec workflow (`/openspec-explore`, `/openspec-propose`, `/openspec-apply-change`, `/openspec-archive-change`)
from inside the code repo, with the name above, for example `openspec new change "fix-parser-errors"`. Artifacts are
written into the store; code edits go in the code repo. Validate with `openspec validate "<change>" --strict` and
`openspec validate --specs --strict`.

- Each store has its own `openspec/config.yaml`, so repo-specific context and rules may go there (`<repo>/openspec/config.yaml` in the
  checkout). The root `openspec/config.yaml` of openspec-store itself applies only to changes of the tooling's own store.
- Name the change and its store in code commits and docs ("change `fix-parser-errors` in the `graflang` store"), not a local path: the change does not live in the repo.
- Tasks that touch code verify against the code repo's own tests; run them from the repo, not from the store.

## 4. Commits (the store has its own history)

- Commit the store and the code repo separately. The store has one git history for all repos, so the
  subject names the repo: `<repo>: <change>: <what changed>` (for example `graflang: fix-parser-errors: add proposal and design`).
- OpenSpec never pulls or pushes. Order matters: commit and push the store FIRST, then the code repo, so a code commit never names
  a change the remote does not have. Ask before pushing either one.
- Before committing in a code repo, run `git status`: if it is mid-merge or mid-rebase, do not commit; tell the user. A pathspec commit
  fails during a merge, and a plain commit then silently concludes the merge.
- Stage only your own files. Code repos often hold the user's unrelated uncommitted work.
- Another session may write to the store at the same time. Different change folders do not conflict; pull before you commit.

## 5. Adding a repo to the store

1. Create the store in the checkout: `<repo>/.openspec-store/store.yaml` (`version: 1`, `id: <repo>`) and `<repo>/openspec/config.yaml`
   (`schema: spec-driven`, no `store:` line: the folder is a root), with empty `specs/` and `changes/archive/`.
   Register it: `openspec store register <repo> --id <repo>` (from the checkout root).
2. `openspec/config.yaml` in the code repo, holding only:
   ```yaml
   store: <repo>

   schema: spec-driven
   ```
   If the repo already has local `openspec/specs` or `openspec/changes`, they win over the `store:` line, so move them first.
3. Migrate any local content into the store under the naming rules above (name changes without a `<repo>__` prefix, keep capabilities flat under
   `specs/`, fix the paths named inside proposals and tasks), `git rm` the local copies, then `cd <repo>` in the checkout and run
   `openspec validate --all --strict`. Fix any docs that named the old local path.
4. Add the repo to `store.registry.yaml` in the checkout (id, folder, name, url, status, notes) and run `openspec-store registry` to regenerate the README table. (`openspec-store register <repo-path> [--id ID]` does steps 1 to 4 and the registry entry.) Commit and push the store, then the repo (pointer file).
5. The skills are global (`~/.claude/skills`); there is no need to run `openspec init` in the repo.

## 6. Another machine

```bash
pipx install openspec-store                   # or: pip install openspec-store
openspec-store connect git@github.com:digital-duck/openspec-store.git     # clones to ~/openspec/openspec-store, registers every store; the same for any other checkout
openspec-store install-skill                  # links ~/.claude/skills/openspec-store to the store checkout
openspec-store status                         # openspec, store and skill all in place?
```

`openspec-store install-skill --force` replaces an existing copy; `--mode copy` copies instead of linking. Without the CLI:
`ln -sfn ~/openspec/openspec-store/openspec_store/skills/openspec-store ~/.claude/skills/openspec-store` (remove a real directory at that path first).
The skill's source of truth is `openspec_store/skills/openspec-store/SKILL.md` in the store repo: edit it there, commit and push it with the store.

## 7. Removing a repo, or moving it to the public checkout

`openspec-store register --id <repo> --remove` (add `--dry-run` first) unregisters the store, moves its folder to
`ARCHIVE/<date>-<repo>/` in the checkout, drops it from the registry, README table and locations, and restores the code repo's
`openspec/config.yaml` from the store's, without the `store:` line. Specs and changes stay in the archive. Ask the user before
running it without `--dry-run`. Never use `openspec store remove`: it deletes the folder.

It commits nothing: commit the store first, then the code repo. On other machines, after pulling: `openspec store unregister <repo>`.
To restore by hand: move the folder back to `<checkout>/<repo>/`, delete its `registry-entry.yaml`, run
`openspec-store register <code-repo> --id <repo>`, and `openspec store register <repo> --id <repo>` if `openspec store list` lacks it.

To move a store to another checkout (the public one by default; `--from`/`--to` pick any two), use `openspec-store move <repo> --check`, then `--dry-run`, then run it. Into a public checkout it only
moves the store of a public repo and audits the files; into a private one it skips both. It keeps the code repo's `store:` line (see the design doc, "Moving a store").

## 8. Test evidence

When asked for test evidence: end each new scenario's heading with an ID `[<capability>.<number>]` (next above the highest used, open changes included; never reused), add ``- **TEST** `tests/test_x.py: test_name` `` under it (or `- **TEST** manual: verify.md check <n>`), and name the ID in a `Covers:` line of that test's docstring. Cite a test only if it checks the scenario's THEN step; otherwise leave the gap and say so.

`openspec-store evidence --repo <repo> --change <change>` saves `evidence.md` in the change's folder, open or archived; `--all` checks the main specs. It runs no test and gaps do not fail it: tell the user which gaps remain.
