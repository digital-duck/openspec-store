# openspec_store

The tooling for the openspec-store checkout: the `openspec-store` command (installs the Claude Code skill, checks the setup, opens the search
page), the roadmap command, the skill itself, and the tests. It is itself a store (`openspec_store/openspec`, id `openspec-store`) for changes to this tooling.
The repo stores it serves sit beside this folder; see the root README for the repo table, naming and layout.

Layout: `src/openspec_store/` (the package), `skills/openspec-store/` (the skill), `tests/`, `docs/`, `openspec/`.

## Search page

`openspec-store ui` opens a read-only page in the browser that searches everything in the store: capabilities, requirements and
scenarios by default, plus changes, deltas, tasks and designs when "Include history" is on.

```bash
pip install './openspec_store[ui]'        # streamlit and work-graph (the openspec area pack, commit 58b0a8c or later)
openspec-store ui                         # builds the graph from every repo store in the checkout, then serves http://localhost:8501
openspec-store ui --code ~/projects/digital-duck/zinet   # also read a code repo, to link scenarios to tests (slower; repeatable)
```

- **Ranking:** keyword, fuzzy (typos) and semantic searches are fused by reciprocal rank; each can be switched off in the sidebar.
  Semantic search uses a local Ollama (`nomic-embed-text`) and says so when it falls back to lexical similarity.
- **Filters:** repo, capability, and status (durable, active, archived).
- **Detail:** select a row to read it with its source path and linked nodes; guessed test links are marked inferred.
- The graph is cached in `~/.cache/openspec-store/` and rebuilt when a file in the store is newer; "Rebuild now" forces it.

## Roadmap

`openspec-store roadmap` writes `openspec/roadmap.graph.yaml`: the repo's milestones, specs and changes, with task progress.

```bash
openspec-store roadmap --repo ui                                 # a registered store id
openspec-store roadmap --repo ~/openspec/openspec-ui             # or a repo path; a `store:` line is followed to its store
openspec-store roadmap --repo ui --print-path                    # where the file is or would be; writes nothing
openspec-store roadmap --repo ui --snapshot mvp-1                # also keep a dated copy of this moment
```

Milestones are optional and hand-written, in `openspec/milestones.yaml` beside the specs; `size` (S, M or L) is optional too:

```yaml
milestones:
  - id: mvp-1
    goal: A human can review every agent checkpoint
    must:
      - add-checkpoint-engine
      - {change: add-review-console, size: M}
    optional:
      - {change: add-graph-view, size: L}      # no such change yet: shown as planned
```

Run it again after OpenSpec work: the file is replaced, and is identical when nothing changed. It is never committed for you. A
`must` item counts as done only when its change is archived. The format is zinet's (`zinet validate`, `zinet render`); the rules
are in zinet's `docs/GUIDE/openspec-roadmap.md`.

A snapshot keeps history without relying on git: `openspec/roadmaps/<date>-<name>.graph.yaml`, never overwritten. Take one when a
milestone is finished or its scope changes, and compare two with `zinet diff`. Its states, task counts and progress stay as they
were; its paths to `.md` files stop resolving once those changes are archived.

## Registering or migrating a repo

**Automated:** `openspec-store register <folder-or-url> [--id <store-id>]` does steps 1 to 4 below. The id defaults to the one in the
repo's `store:` line, else to the folder name, lower-cased (`SPL.py` becomes `spl-py`); pass `--id ui` for another one.

```bash
openspec-store register ~/openspec/openspec-ui --dry-run               # show the plan, change nothing
openspec-store register ~/openspec/openspec-ui                         # a folder: its `store:` line says `ui`
openspec-store register https://github.com/digital-duck/zinet          # a URL: clone it, then register the clone
```

**A URL** (`https://`, `ssh://`, `file://` or `user@host:path`) is cloned with your own git setup into
`$OPENSPEC_UI_WORKTREE_DIR/<repo-name>`, by default `~/openspec/worktree/<repo-name>`. A clone of the same URL already there is used
as it is (not pulled); any other folder or file there stops the command. A user or token in the URL is not kept: not in the clone's
`origin`, not in the registry. These clones are your working copies, so push your work before deleting the folder.

**Where the code is** is recorded for this machine in `<checkout>/repo.locations.yaml`, which git ignores, so local paths never reach
the shared registry. Registering a repo that already points at its store only records its location: run it once for each repo
registered earlier, or again after moving one. See what is recorded:

```bash
openspec-store locations            # each registered store, its code folder (or missing) and URL
openspec-store locations --json     # the same for tools; writes nothing
```

It creates the store folder in the checkout (the parent of the registered `openspec-store` folder; `--store PATH` overrides), registers it
with `openspec`, moves the repo's local capabilities, changes and archived changes into it with their names unchanged, and writes the
`store:` pointer into the repo's `openspec/config.yaml`. It adds the repo to `store.registry.yaml` (id, folder, name, url from `git remote`,
status `integrated`; `--status` and `--notes` set the last two) and regenerates the README "Repos" table from it. The repo's old `config.yaml` (context and rules) becomes the store's. The moved
files are removed from the repo with `git rm`. It stops before changing anything if the id is registered elsewhere, a name would clash,
or the repo points at a different store. Then run `openspec validate --all --strict` (it does) and do the commits of step 5 by hand: it commits nothing. Edit a status or note in `store.registry.yaml`, then run `openspec-store registry` (`--check` to test the table is current).
Check the moved files for old local paths, and a comment such as "no `store:` line, runs standalone" that is now wrong.

**A repo with no `openspec/` folder** (never ran `openspec init`) needs no `openspec init` and no migration: the command prints
"nothing (no local specs or changes)", skips step 3, and creates `openspec/config.yaml` in the repo with just the `store:` pointer.
`openspec context` and `openspec list` then work from that repo at once, and the skills are global.

The manual steps follow.

Each code repo gets its own store: a folder `<repo>/` in the checkout that is an OpenSpec root, registered under the id `<repo>`.
The store id can differ from the code directory name (the `SPL.py` directory is the `spl-py` store). Do not put the repo in change
names: the store is the namespace. The skill's section 5 ("Adding a repo to the store") has the same steps for Claude.

**1. Create the store** (in the checkout, `~/openspec/openspec-store`):

```bash
cd ~/openspec/openspec-store
mkdir -p <repo>/.openspec-store <repo>/openspec/specs <repo>/openspec/changes/archive
printf 'version: 1\nid: <repo>\n' > <repo>/.openspec-store/store.yaml
printf 'schema: spec-driven\n' > <repo>/openspec/config.yaml     # no `store:` line: this folder is a root
openspec store register <repo> --id <repo>
```

**2. Point the code repo at it.** Replace the code repo's `openspec/config.yaml` with only:

```yaml
store: <repo>

schema: spec-driven
```

A repo with its own `openspec/specs` or `openspec/changes` is *not* redirected: the local folders win over the `store:` line.
Migrate them first (step 3), then remove them.

**3. Migrate existing local content** (skip for a new repo):

- Move each capability to `<repo>/openspec/specs/<capability>/`, flat, with no `<repo>/` level.
- Move active changes to `<repo>/openspec/changes/<change>/` and archived ones to `<repo>/openspec/changes/archive/<date>-<change>/`.
- Drop any `<repo>__` prefix from names of *new* changes. Keep the names of existing changes, even if prefixed: commits and docs cite them.
- Fix paths named inside proposals, tasks and docs (`specs/<capability>/spec.md`, no repo level).
- `git rm -r` the local `openspec/specs` and `openspec/changes` in the code repo.

**4. Validate** from the store folder: `cd <repo> && openspec validate --all --strict`. From the code repo, `openspec context` should
say `Using OpenSpec root: <repo>`.

**5. Record and commit.** Add the repo to `store.registry.yaml` (the root README table is generated from it: `openspec-store registry`). Commit the store first, with the subject
`<repo>: <what changed>`, then the code repo (the `config.yaml` pointer and the removed local copies); push the store before the
code repo, so no code commit names a change the remote lacks. Other machines register the new store as in the clone steps below.

No `openspec init` is needed in the repo: the skills are global.

## The `openspec-store` skill and CLI

`openspec_store/skills/openspec-store/SKILL.md` teaches Claude Code the naming and commit rules above, so a session in any integrated repo knows how to
add a change to the store. It is global (not per repo). The `openspec-store` command installs it. On a new machine, copy and paste:

```bash
git clone git@github.com:digital-duck/openspec-store.git ~/openspec/openspec-store
# register the checkout's stores first, as in the root README ("Using the store")
# Until zinet 0.4.0 is on PyPI, `pip install` needs it from git first:  pip install git+https://github.com/digital-duck/zinet
# (with pipx: pipx install --preinstall git+https://github.com/digital-duck/zinet ~/openspec/openspec-store/openspec_store)
pipx install ~/openspec/openspec-store/openspec_store        # or: pip install ~/openspec/openspec-store/openspec_store
# to work on the tooling instead: pip install -e ~/openspec/openspec-store/openspec_store   # editable, code changes apply at once
openspec-store install-skill
openspec-store status
```

Start a new Claude Code session afterwards so it picks the skill up.

- `openspec-store install-skill` links `~/.claude/skills/openspec-store` to the skill in your store checkout, so a `git pull` here updates it.
  With no registered checkout it copies the skill bundled in the package. Options: `--mode link|copy`, `--force` (replace what is
  there), `--dry-run`, `--skills-dir DIR`. It honours `$CLAUDE_CONFIG_DIR`.
- `openspec-store status` checks that `openspec` is on `PATH`, that the store is registered, and that the skill is installed and current
  (exit 1 if not).
- Without cloning first: `pipx install git+ssh://git@github.com/digital-duck/openspec-store.git` then `openspec-store install-skill`. That
  installs a copy; after `pipx upgrade openspec-store` run `openspec-store install-skill --force` to refresh it.
- By hand, without the CLI: `mkdir -p ~/.claude/skills && ln -sfn ~/openspec/openspec-store/openspec_store/skills/openspec-store ~/.claude/skills/openspec-store`.

The skill's source of truth is `openspec_store/skills/openspec-store/SKILL.md` in this repo. Edit it here, commit and push it with the store.
Each integrated repo's `CLAUDE.md` also carries a short `## OpenSpec` section with the same rules.

Development: `cd openspec_store && pip install -e ".[dev]" && pytest`. The editable install picks up code changes with no reinstall (the package is `src/openspec_store/`).
The tests also run without an install (`tests/conftest.py` puts `src/` on the path). A regular `pip install .` copies the code: reinstall it
with `pip install --force-reinstall --no-deps .` after a change.
