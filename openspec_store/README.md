# openspec_store

`openspec-store` 0.1.0 is on [PyPI](https://pypi.org/project/openspec-store/). The tooling for the [openspec-store](https://github.com/digital-duck/openspec-store) checkout: the `openspec-store` command, the Claude Code skill, a search page and the tests. It keeps OpenSpec specs and changes **outside** the code repos, one store per repo.

> **Use it with [openspec-console](https://github.com/digital-duck/openspec-console).** `openspec-store` manages the stores; the openspec-console app shows a repo's roadmap, specs and changes beside a chat with Claude Code, and runs this command to list repos and write roadmaps. Installing `openspec-console` ([PyPI](https://pypi.org/project/openspec-console/)) installs `openspec-store`; with stores in a private and a public checkout, the Console reads both.

## Install

```bash
pipx install openspec-store            # or: pip install openspec-store
# from a clone: pipx install ./openspec_store   (pip install -e ./openspec_store for development)
openspec-store install-skill           # the Claude Code skill; start a new Claude Code session afterwards
openspec-store status                  # checks openspec, the store and the skill
```

`zinet>=0.4.0` is a dependency and installs from PyPI.

## Commands

| Command | Does |
|---|---|
| `openspec-store register <folder-or-url> [--id ID]` | Create the repo's store, move its specs and changes in, point the repo at it. `--dry-run` shows the plan |
| `openspec-store register --id ID --remove` | The reverse: unregister and archive the store, restore the repo's config |
| `openspec-store publish ID [--check \| --dry-run]` | Move a store from the private checkout to the public one, after checking the code repo is public and the store holds nothing private |
| `openspec-store locations [--json]` | Each registered store with its code folder |
| `openspec-store registry [--check]` | Regenerate the README table from `store.registry.yaml` |
| `openspec-store roadmap --repo ID [--snapshot NAME]` | Write `openspec/roadmap.graph.yaml` from milestones, specs and changes |
| `openspec-store ui` | Read-only search page over every store (`pip install './openspec_store[ui]'`) |
| `openspec-store install-skill`, `status` | Install the skill; check the setup |

Nothing here commits or pushes for you, except `publish`, which makes one commit in each checkout (never a push).

## Quick use

```bash
openspec-store register ~/openspec/openspec-ui --dry-run    # a repo with local openspec/ folders: show what would move
openspec-store register ~/openspec/openspec-ui              # do it; then commit the store, then the code repo
openspec-store publish zinet --dry-run                      # checks, then every step; nothing written
openspec-store roadmap --repo ui --print-path               # where the roadmap file is; writes nothing
```

Then use OpenSpec in the repo as usual (`openspec list`, `/openspec-propose`, ...). The Console picks the repos up from `openspec-store locations`.

## Develop

```bash
cd openspec_store && pip install -e ".[dev]" && pytest
```

Layout: `src/openspec_store/` (package), `skills/openspec-store/` (the skill), `tests/`, `docs/DEV/`, `openspec/` (this tooling's own store, id `openspec-store`).

## More

[docs/DEV/store-design.md](https://github.com/digital-duck/openspec-store/blob/main/openspec_store/docs/DEV/store-design.md): the details of each command (register and migrate steps, publish checks and rollback, roadmap and milestones format, search page, skill install) and how it works with openspec-ui. Naming, layout and working rules are in the [root README](https://github.com/digital-duck/openspec-store#readme).
