# OpenSpec-Store

Tooling and a worked example for keeping OpenSpec specs and changes **outside** the code repos, in one git repo with **one
OpenSpec store per code repo**. Each code repo keeps only a pointer (`store: <repo>` in its `openspec/config.yaml`).

Install the tooling from [PyPI](https://pypi.org/project/openspec-store/) (`pipx install openspec-store`, or `pip install openspec-store`); the stores below come from cloning this repo.

This checkout holds:

- `openspec_store/`: the tooling. The `openspec-store` command, the Claude Code skill, and a search page over every store. It is also
  what [openspec-console](https://github.com/digital-duck/openspec-console) needs to list repos and write roadmaps.
- the stores of repos that are public, one folder each, listed in the table below. A store gets here from a private checkout with
  `openspec-store move <id>`, which checks that the code repo is public and that the store holds nothing private.

> **Use it with [openspec-console](https://github.com/digital-duck/openspec-console).** `openspec-store` keeps the specs and changes; the openspec-console
> app shows a repo's roadmap, specs and changes beside a chat with Claude Code, and runs `openspec-store` to list repos and write roadmaps.
> `pip install openspec-console` ([PyPI](https://pypi.org/project/openspec-console/)) brings `openspec-store`; point it at this checkout (and your private one) with `OPENSPEC_UI_STORE_DIR`.

It is a container, not a store itself. To use it for your own repos, keep your own checkout (private, if you like), register your repos
as described under [Using the store](#using-the-store), and install the tooling from here.

## Stores

The table is generated from [`store.registry.yaml`](store.registry.yaml), which `openspec-store register` updates. Edit status and notes there, then run `openspec-store registry`.

<!-- registry:begin (generated from store.registry.yaml by `openspec-store registry`; edit the yaml, not this table) -->
| Repo | Store folder / id | Status | Notes |
|---|---|---|---|
| this repo (`openspec_store/`) | `openspec_store` / id `openspec-store` | tooling | changes to the tooling |
| [notes](https://github.com//digital-duck/notes) | `notes` | integrated |  |
| [zinet](https://github.com/digital-duck/zinet) | `zinet` | integrated / improved | the `graph.yaml` format shared by the others |
| [graflang](https://github.com/digital-duck/graflang) | `graflang` | integrated / improved |  |
| [app-graph](https://github.com/digital-duck/app-graph) | `app-graph` | integrated / improved | migrated from repo-local OpenSpec |
| [cve-coder](https://github.com/digital-duck/cve-coder) | `cve-coder` | integrated |  |
| [dd-chat](https://github.com/digital-duck/dd-chat) | `dd-chat` | integrated |  |
| [spl-py](https://github.com/digital-duck/SPL.py) | `spl-py` | integrated | SPL language and the `spl3` CLI (the code repo's directory is `SPL.py`; the store id `spl-py` avoids the dot in names) |
| [openspec-console](https://github.com/digital-duck/openspec-console) | `ui` | integrated | audit and approval console over OpenSpec for Claude Code (the GitHub repo is `openspec-console`, the local folder is `openspec-ui`; the store id is `ui`) |
| [work-graph](https://github.com/digital-duck/work-graph) | `work-graph` | integrated / improved | its OpenSpec reader understands this layout |
<!-- registry:end -->

The store id is the name in the code repo's `store:` line. It is the folder name, except for the tooling (folder `openspec_store`, id `openspec-store`).

## Layout

```
openspec-store/                      this checkout (a git repo; not an OpenSpec root)
  <repo>/                            one folder per repo; each is an OpenSpec root
    .openspec-store/store.yaml         the store's id (<repo>)
    openspec/
      config.yaml                      schema, context and rules for this repo only
      specs/<capability>/spec.md       durable behaviour
      changes/
        <change>/                      active changes
        archive/<date>-<change>/
  openspec_store/                       the tooling, and its own store (id openspec-store)
    src/openspec_store/ skills/ tests/ docs/ pyproject.toml README.md
    openspec/ .openspec-store/         changes to the tooling
  README.md  LICENSE  .gitignore
```

Because each store has its own `openspec/config.yaml`, a repo's `context` and `rules` go there, not in a shared file.

## Naming convention

Each repo is a separate store and so its own namespace: specs and changes never share a folder with another repo's, so **names carry
no repo prefix**.

| Thing | Format | Example |
|---|---|---|
| Store id | `<repo>` | `zinet` |
| Change | `<kebab-change>` | `add-todo-sql-mobile` |
| Archived change | `<date>-<kebab-change>` (the CLI adds the date) | `2026-12-10-code-review` |
| Capability (spec) | `<capability>`, kebab-case | `graph-loading`, stored as `zinet/openspec/specs/graph-loading/spec.md` |

- Changes and capabilities are kebab-case. Do not put the repo in the name (`fix-parser-errors`, not `graflang__fix-parser-errors`):
  the folder says which repo it is. Two repos may use the same change name.
- Older changes keep their `<repo>__<change>` names (nothing is renamed, so commits and docs that cite them stay valid). Both forms
  load. Tools that merge stores (the search page, work-graph) give every change the id `<repo>__<change>`, taking the repo from the
  store's id, so `add-x` in the `app-graph` store and `app-graph__add-x` are the same change and `fix-tests` in two stores stay apart.
- A capability belongs to the store of the repo whose behaviour it describes. There is no `<repo>/` level under `specs/`, and a delta
  file is `changes/<change>/specs/<capability>/spec.md`. A contract shared by several repos has no home yet; ask before creating one.
- Name capabilities for durable behaviour (`mobile-auth`), not for the work in a change.
- Tools that need a repo-qualified id (the search page, work-graph's scenario ids) build it as `<repo>/<capability>` from the store's id,
  for example `app-graph/mobile-notes#note-list/empty-list`.

## Using the store

**Your own stores.** You do not need this checkout: the tooling comes from PyPI. Make your own, private unless every repo in it is public:

```bash
openspec-store setup                                         # an empty checkout, ~/openspec/my-store (or name a folder)
openspec-store register ~/projects/app --store ~/openspec/my-store
openspec-store backup --store ~/openspec/my-store --remote git@github.com:YOU/my-store.git --push   # an empty private repo you created
```

`backup` without `--push` only says whether the checkout is backed up. With it, everything uncommitted there is committed and pushed, unless the repo is public or its visibility is unknown.

**A checkout that exists,** on each machine once. This clones it under `~/openspec` and registers every store in it with OpenSpec:

```bash
openspec-store connect git@github.com:YOU/my-store.git        # or a folder
openspec-store connect https://github.com/digital-duck/openspec-store --only zinet     # one store of this checkout, as an example
openspec store list
```

A store id that is already registered at another folder is left as it is. The path of a store is always the **repo's own folder**, not the checkout.

Registering `~/openspec/openspec-store` itself would point an id at the container, which holds no `openspec/` folder; use
`openspec store unregister <id>` (it deletes nothing) and register the right folder.

In a code repo, once: put this in `openspec/config.yaml`, with the repo's store id (the repo keeps no `specs/` or `changes/` folders of
its own):

```yaml
store: app-graph
schema: spec-driven
```

Then use OpenSpec from inside the repo as usual (`openspec list`, `/openspec-explore`, `/openspec-propose`, `/openspec-apply-change`,
`/openspec-archive-change`). Commands print `Using OpenSpec root: <repo> (...)` when they run against the store, and `openspec list`
shows only that repo's changes. Check the setup with `openspec context` and `openspec store doctor <id>`.

To edit a store's files by hand, `cd ~/openspec/openspec-store/<repo>` first: `openspec` acts on the root of the folder you are in, and
the checkout root is not one.

## Tooling

The `openspec-store` command ([PyPI](https://pypi.org/project/openspec-store/), `pipx install openspec-store`), the Claude Code skill (`openspec-store`), the search page and their tests live in
[`openspec_store/`](openspec_store/README.md): install the skill with `openspec-store install-skill`, check the machine with
`openspec-store status`, and search every store with `openspec-store ui`. The skill teaches Claude Code the naming and commit rules in this
file, so a session in any integrated repo knows how to add a change to its store. The details are in [`openspec_store/docs/DEV/store-design.md`](openspec_store/docs/DEV/store-design.md); the companion console is [openspec-console](https://github.com/digital-duck/openspec-console).

## Working rules

- OpenSpec never pulls or pushes. Pull before you start and push after you archive, or other checkouts show stale specs.
- Commit order: commit and push the store first, then the code repo, so a code commit never refers to a change the remote does not have.
  The store has one git history for every repo, so a store commit subject names the repo: `<repo>: <change>: <what changed>`
  (for example `app-graph: add-tasks-graph: add proposal and design`).
- Name the change and its store in code commits and docs (for example "change `add-todo-sql-mobile` in the `app-graph` store"); the change
  lives here, the code lives in the repo.
- Adding a repo: create `<repo>/.openspec-store/store.yaml` (`version: 1`, `id: <repo>`) and `<repo>/openspec/config.yaml`
  (`schema: spec-driven`), move any existing specs and changes in under the naming convention above, register it
  (`openspec store register <repo> --id <repo>`), put `store: <repo>` in the code repo's `openspec/config.yaml`, add a row to the table
  above, and commit. Check with `cd <repo> && openspec validate --all --strict`.
- The store is a beta OpenSpec feature; commands and file formats may change between releases.
