# openspec-store: design and reference

The details behind the [README](../../README.md). The command is the other half of a pair: [openspec-console](https://github.com/digital-duck/openspec-console)
runs it to list repos and write roadmaps, and it is installed with the Console (see "Used with openspec-console" below).

## 1. What it is

A package, `openspec_store` (`src/openspec_store/`), that gives one command, `openspec-store`, for a checkout of OpenSpec stores:

| Command | Does |
|---|---|
| `register` | Add a repo's store (or `--remove` it), keep `store.registry.yaml`, the README table and `repo.locations.yaml` |
| `move` | Move a store from one checkout to another; into a public one only after checks |
| `locations` | List each registered store with its code folder (`--json` for tools) |
| `registry` | Regenerate the README "Repos" table from `store.registry.yaml` |
| `roadmap` | Write a repo's `roadmap.graph.yaml` from milestones, specs and changes |
| `ui` | Read-only search page over every store |
| `install-skill`, `status` | Install the Claude Code skill; check the setup |

The package is also a store itself (`openspec_store/openspec`, id `openspec-store`) for changes to this tooling. The repo stores
sit beside this folder; the root README has the table, naming and layout. Layout here: `src/openspec_store/` (the package),
`skills/openspec-store/` (the skill), `tests/`, `docs/`, `openspec/`.

## 2. Used with openspec-console

`openspec-store` owns the stores; `openspec-console` is the console over them. The Console runs `openspec-store locations --json` and
`openspec-store roadmap`, and declares `openspec-store` as a dependency, so `pip install` of the Console installs this command. With stores in
two checkouts (private and public, since `move` moves a store between them) the Console reads both, with `OPENSPEC_UI_STORE_DIR=<a>:<b>`,
and offers a Store dropdown above Repo. A store published here stays usable there: the repo id does not change.

## 3. Search page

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

## 4. Roadmap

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

## 5. Registering or migrating a repo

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

### Setting up a checkout

`setup`, `connect` and `backup` (module `checkout.py`) are about the folder that holds the stores; `register` is about one code repo. They ask nothing on the terminal, so the Console can run them.

- **`setup [FOLDER]`** writes `store.registry.yaml`, a README with the table markers and a `.gitignore` for `repo.locations.yaml`, and makes one commit. It refuses a folder that is not empty. If git refuses the commit, the checkout is kept and the reason is given.
- **`connect SOURCE`** registers every child folder that has an `openspec/` folder, except `ARCHIVE/`. The id is the one in `store.yaml`, else the registry's, else the folder name with `_` as `-`. An id registered at another folder is reported as `skipped` and left alone. Registering the tooling's own store (`openspec-store`) makes its checkout the default for `register`; use `--only` if you just want examples.
- **`backup --store FOLDER`** reads only: the remote, uncommitted files, and commits that no remote-tracking branch has. It does not fetch. `--push` commits all of the uncommitted files, then pushes the current branch, never by force. It asks `gh` first; anything but a private repo needs `--allow-public`.
- URLs that carry a user name, password or token are refused.

A repo whose store is already registered has its location recorded in the checkout that holds the store. Naming another one with `--store` is refused.

## 6. Removing a repo

`openspec-store register --id <store-id> --remove` is the reverse of `register`. It unregisters the store with `openspec` (never
`openspec store remove`, which deletes the folder), moves the store's folder to `<checkout>/ARCHIVE/<date>-<id>/` with all its files
and a copy of its registry entry, removes it from `store.registry.yaml`, the README table and `repo.locations.yaml`, and gives the
code repo its `openspec/config.yaml` back (the store's, without the `store:` line). Specs and changes stay in the archive. It commits
nothing.

```bash
openspec-store register --id notes --remove --dry-run     # the archive folder and the config it would restore; nothing changes
openspec-store register --id notes --remove
```

It stops before changing anything for an unknown id, the tooling store, an id registered at another folder, or an archive folder that
already exists. If the code repo is not recorded, is missing, or does not point at the store, the store is still archived and a warning
says the config was not restored. Commit the store first, then the code repo; on other machines, after pulling, run
`openspec store unregister <id>`. To restore by hand: move the folder back, delete its `registry-entry.yaml`, and run
`openspec-store register <code-repo> --id <id>`. `move` archives a store the same way, but leaves the code repo's `store:` line alone.

## 7. Moving a store

A private checkout holds the stores of every repo; the public one should hold only the stores of **public** repos.
`openspec-store move <id>` **moves** a store from one checkout to another, in either direction or between any two. It is a move, not a copy: `openspec store register`
gives an id one path per machine, so the store is live in one checkout only. The id stays the same, so the code repo's `store:` line
needs no edit.

```bash
openspec-store move zinet --check           # run the checks only; exit 1 if any would stop the move
openspec-store move zinet --dry-run         # the checks, then every step it would take; nothing is written
openspec-store move zinet                   # do it
```

The source is the checkout where `openspec store list` has the id and the target is the one that holds the registered
`openspec-store` folder; `--from PATH` and `--to PATH` override either, so a store can go from a public checkout to a private one, or between two private ones. Before it changes anything it checks, and reports together:

| Check | Stops the move when |
|---|---|
| Nothing in the way | the id is the tooling, the source and target are the same checkout, the store folder or its registry entry is missing, the target already has the folder or entry, the store has **uncommitted changes**, or either checkout is not a git checkout with a registry |
| The code repo is public (only into a public target, see below) | `gh repo view <url>` says it is private or internal, the registry entry has no `url`, or `gh` is missing or fails (it never reads "unknown" as public) |
| Audit of the store's files (only into a public target) | a text file, `decisions.yaml` included, has a credential (private-key header, token or API key of a well-known provider, bearer token), a home-folder path such as `/home/<name>/`, a personal email (not `noreply`, `example` or `git@host` addresses), or the url or id of another store whose code repo is not public. Each finding is listed as `file:line: kind` |

**When the last two checks apply.** They protect a public checkout, so they run unless the target's own repo is shown to be not public:
the target's `origin` remote is asked of `gh`, and a `private` or `internal` answer means the move needs only the first check (the report
says `visibility: not checked` and `audit     : not needed`). A public target keeps both checks. A target with no `origin`, or one `gh` cannot
read, is treated as possibly public, so the checks run (`--force` lets them through, and so does giving the target a private remote).

`--force` skips the visibility check and lets audit findings through, and says so in the output and in both commit messages. It
never overrides the first check, and does nothing when the target is not public.

Then it copies the store's folder to the target, moves the recorded code folder (`repo.locations.yaml`), registers the id at the
target, moves the source folder to `ARCHIVE/<date>-<id>/` with a `registry-entry.yaml` (adding `moved_to` and `moved_on`; entries archived by the old `publish` command say `published_to` and `published_on`),
moves the registry row, regenerates both README tables, and makes **one commit in each checkout**: `<id>: move: from <source>` in the target, `<id>: move: to <target>` in the source. Only the paths it touched are committed, so other
uncommitted work stays as it was. `--no-commit` leaves the changes staged instead. **Nothing is pushed**: push both checkouts
yourself, and on another machine pull both, then `openspec store unregister <id>` and `openspec store register <target>/<folder> --id <id>`.

The target gets the store as it is now, **with no history**: its earlier commits stay in the source checkout. If a step fails the
steps already done are undone (the copy, the registration, the archive, the registry rows, a commit already made) and the message says
so; if an undo fails too, the message lists what is left to do by hand.

The audit finds patterns, not meaning. **Skim the store before the first move into a public checkout**: names, plans or business details it cannot
recognise are still yours to catch.

## 8. The `openspec-store` skill and CLI

`openspec_store/skills/openspec-store/SKILL.md` teaches Claude Code the naming and commit rules above, so a session in any integrated repo knows how to
add a change to the store. It is global (not per repo). The `openspec-store` command installs it. On a new machine, copy and paste:

```bash
git clone git@github.com:digital-duck/openspec-store.git ~/openspec/openspec-store
# register the checkout's stores first, as in the root README ("Using the store")
# zinet (>=0.4.0) comes from PyPI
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

