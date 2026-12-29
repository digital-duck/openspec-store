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

## Migrating from graph-store

`openspec-store` replaces the old `graph-store` package, command and skill. The package still provides a `graph-store` command that runs the same CLI and prints a deprecation notice to stderr. **The alias is temporary** and will be removed in a later release. It is not in 0.1.0, so until the next release install from a clone.

On each machine, in the Python environment that has the old package:

```bash
pip uninstall graph-store                                # first: both packages provide a `graph-store` script
pip install --force-reinstall -e ./openspec_store        # from a clone; also restores the script if it was already installed
rm ~/.claude/skills/graph-store                          # the old skill link (`rm -r` if it is a folder)
openspec-store install-skill                             # then start a new Claude Code session
openspec-store status                                    # reports anything old that is left
```

`status` checks for the old package only in its own environment, so with `pipx` check the other environments yourself. openspec-ui already runs `openspec-store` by default. If you set `OPENSPEC_UI_STORE_COMMAND=graph-store`, unset it or change it to `openspec-store`; the alias keeps it working until you do.

## Commands

| Command | Does |
|---|---|
| `openspec-store setup [FOLDER]` | Create an empty checkout for your stores (default `~/openspec/my-store`): a git repo with one commit |
| `openspec-store connect <folder-or-url> [--only ID \| --none]` | Use a checkout that exists: clone a URL under `~/openspec`, register its stores with OpenSpec |
| `openspec-store backup --store FOLDER [--remote URL] [--push]` | Say whether a checkout is backed up; with `--push`, commit what is uncommitted there and push. A repo that is public or of unknown visibility needs `--allow-public` |
| `openspec-store register [<folder-or-url>] [--id ID]` (no folder: the current one) | Create the repo's store, move its specs and changes in, point the repo at it. `--dry-run` shows the plan |
| `openspec-store register --id ID --remove` | The reverse: unregister and archive the store, restore the repo's config |
| `openspec-store move ID [--from PATH] [--to PATH] [--check \| --dry-run]` | Move a store from one checkout to another (default: private to public). Into a public checkout it first checks the code repo is public and the store holds nothing private |
| `openspec-store locations [--json]` | Each registered store with its code folder |
| `openspec-store registry [--check]` | Regenerate the README table from `store.registry.yaml` |
| `openspec-store roadmap --repo ID [--snapshot NAME]` | Write `openspec/roadmap.graph.yaml` from milestones, specs and changes |
| `openspec-store evidence --repo ID (--change NAME \| --all)` | Report which tests cover which spec scenarios; for a change, saved as its `evidence.md`. See [Test evidence](#test-evidence) |
| `openspec-store ui` | Read-only search page over every store (`pip install './openspec_store[ui]'`) |
| `openspec-store install-skill`, `status` | Install the skill; check the setup |

`setup`, `connect` and `backup` take `--json`; `setup` and `connect` take `--dry-run`. Nothing here commits or pushes for you, except `setup` (the first commit), `backup --push`, and `move`, which makes one commit in each checkout (never a push).

## Quick use

```bash
openspec-store register ~/openspec/openspec-ui --dry-run    # a repo with local openspec/ folders: show what would move
openspec-store register ~/openspec/openspec-ui              # do it; then commit the store, then the code repo
openspec-store move zinet --dry-run                         # checks, then every step; nothing written
openspec-store roadmap --repo ui --print-path               # where the roadmap file is; writes nothing
```

Then use OpenSpec in the repo as usual (`openspec list`, `/openspec-propose`, ...). The Console picks the repos up from `openspec-store locations`.

## Test evidence

To record which test covers which scenario, give the scenario an ID, cite the test under it, and name the ID in the test:

```markdown
#### Scenario: No citation [test-evidence.5]
- **WHEN** a scenario with an ID has no `TEST` line
- **THEN** the report lists it as a gap
- **TEST** `tests/test_evidence.py: test_a_scenario_nothing_cites_is_a_gap`
```

```python
def test_a_scenario_nothing_cites_is_a_gap(world):
    """Covers: test-evidence.5"""
```

An ID is `<capability>.<number>`, the next number above the highest used in that capability, and is never reused. A method is cited as `tests/test_x.py: Class::test_name`, a check a person makes as `manual: verify.md check 3`. Then `openspec-store evidence --repo ID --change NAME` compares both sides, for an open or an archived change, and saves `evidence.md` in the change's folder; `--all` checks the main specs. `--repo` also takes a path, to check a worktree. No test is run, gaps do not fail the command, and a citation does not prove that the test checks its scenario.

## Develop

```bash
cd openspec_store && pip install -e ".[dev]" && pytest
```

Layout: `src/openspec_store/` (package), `skills/openspec-store/` (the skill), `tests/`, `docs/DEV/`, `openspec/` (this tooling's own store, id `openspec-store`).

## More

[docs/DEV/store-design.md](https://github.com/digital-duck/openspec-store/blob/main/openspec_store/docs/DEV/store-design.md): the details of each command (register and migrate steps, move checks and rollback, roadmap and milestones format, search page, skill install) and how it works with openspec-ui. Naming, layout and working rules are in the [root README](https://github.com/digital-duck/openspec-store#readme).
