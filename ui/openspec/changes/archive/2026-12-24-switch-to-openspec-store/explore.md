# Explore: switch openspec-ui from `graph-store` to `openspec-store`

Status: exploration, for review. Nothing here is decided. Findings below were read from the code and measured with read-only commands on 2026-12-23. Items marked **[decide]** need your answer before `proposal.md` is written.

## 1. Why this exists

The `graph-store` repo is private and holds both the tooling and every store (yours, personal ones included). To publish, the tooling moves to a new public repo, `openspec-store`, with its command renamed to `openspec-store` and four demo stores (zinet, graflang, app-graph, work-graph). The public copy is built (local repo `~/openspec/openspec-store`, two commits, not pushed). The old private repo stays and keeps all the real stores.

openspec-ui must be able to run on the new command **without losing access to the private stores**. That is the whole change.

## 2. What openspec-ui uses today

One external command, run as a subprocess by `RoadmapTool` (`src/openspec_ui/roadmap.py`):

| Call | Used for | Where |
|---|---|---|
| `<cmd> locations --json` | the repo picker, each repo's code folder, `missing`, url | `RoadmapTool.stores` |
| `<cmd> roadmap --repo=<id> [--snapshot N]` | write / refresh a roadmap | `RoadmapTool._graph_store` |
| `<cmd> register <folder>` | **only named in hint text**, never run by the engine | chat.py, console_page.py, chat_panel.py |

The command is chosen by `OPENSPEC_UI_GRAPH_STORE` (default `graph-store`), field `Settings.graph_store_binary` (`config.py:31,64`). So the command name is **already configurable**; what is hardcoded is the name inside messages (about 15 places in 4 files plus README and tests).

`openspec` (the OpenSpec CLI) is called separately for its own things and is unaffected.

## 3. The finding that shapes the design

`locations` does not take its data from the command itself. It reads it from a **checkout**:

```
  openspec store list (OpenSpec's global registry, one per machine)
        |  all registered stores: id + root                     -> rows of the picker
        v
  <checkout>/repo.locations.yaml  (id -> code folder, per machine) -> the "path" of each row
  <checkout>/store.registry.yaml  (id -> url)                      -> the "url" of each row
```

and the checkout is found as: `--store DIR` if given, else *the parent of the store registered under the tool's own id* (`registered_stores()[STORE_ID].parent`, `cli.py` locations/register/registry/ui).

The tool's own id is `graph-store` today (folder `graph_store`, inside the private checkout) and will be `openspec-store` (inside the public checkout). So after a naive switch the new command looks in the **public demo checkout**, which has no locations for your repos.

Measured (read-only, `graph-store locations --json`):

| Checkout used | Stores listed | With a code folder |
|---|---|---|
| `~/openspec/graph-store` (today) | 20 | 19 |
| an empty folder (what a naive switch looks like) | 20 | **1** |

The picker would still list all 20 stores (that part comes from OpenSpec's global registry), but 19 would show no code folder, so the chat is disabled for them ("No code folder is known"). It fails quietly, which is the worst kind.

## 4. Good news: the Console needs no change in the tool

`locations` and `register` and `registry` already accept `--store DIR`. `roadmap` does not need a checkout at all: it resolves the repo through OpenSpec's global registry (`repos.resolve_root(value, registered_stores())`). So openspec-ui can be made fully switchable **on its own side**, by passing the checkout it wants:

```
  OPENSPEC_UI_STORE_COMMAND=openspec-store          which command
  OPENSPEC_UI_STORE_DIR=~/openspec/graph-store      which checkout   -> <cmd> locations --json --store <dir>
```

The tool-side improvement (an env var such as `OPENSPEC_STORE_DIR`, so `register` and `registry` at a terminal also find the right checkout without `--store` every time) is nice for people, not required for the Console. It belongs to the tooling's own store, a separate change, and the user said to leave `openspec-store` alone for now. See section 8.

## 5. Options for "which checkout"

| Option | How | For | Against |
|---|---|---|---|
| A. Console setting | `OPENSPEC_UI_STORE_DIR` (+ Settings page), passed as `--store` to `locations` | Works today with both old and new tool; no tool change; explicit | One more setting; unset means "tool's own guess" |
| B. Tool env var | `OPENSPEC_STORE_DIR` read by the tool | Fixes terminal use too | Needs a tool change; Console would just inherit it |
| C. Tool config file | `~/.config/openspec-store/config.yaml` | Survives new shells | More surface; two places to look |
| D. Move locations to the user's config dir | `repo.locations.yaml` leaves the checkout | Removes the coupling for good; the file is per-machine and git-ignored anyway | Migration; touches `register`, `locations`, tests, tool docs |

**Recommendation: A now, B in the tool later, D only if the coupling keeps hurting.** A is the only one that is entirely in this repo and works against the tool you have installed right now.

**[decide 1]** When `OPENSPEC_UI_STORE_DIR` is unset, do we (a) pass nothing and let the tool guess, as today, or (b) warn on the Settings page when the number of stores with a code folder is suspiciously low? Recommendation: (a) plus a visible line on the Settings page showing *command, version, checkout* so a wrong checkout is noticeable. A threshold warning invents a rule.

## 6. Options for "which command"

| Option | Behaviour | Risk |
|---|---|---|
| 1. Setting only | `OPENSPEC_UI_STORE_COMMAND`, default stays `graph-store` until you flip it | Explicit; nothing changes by surprise |
| 2. Auto-detect | use `openspec-store` if on `PATH`, else `graph-store` | If both are installed it silently picks the new one, which may point at a different checkout (section 3) |
| 3. Default flips | default becomes `openspec-store`, no fallback | Breaks anyone who has only the old one |

**Recommendation: 1 now.** Flip the default to `openspec-store` later, in a small change, once it is published and you have switched your own machine. Keep `OPENSPEC_UI_GRAPH_STORE` working as an alias for one release (read it when the new name is unset) so the existing shell setups do not break. If both are set, the new name wins.

**[decide 2]** Is a one-release alias enough, or do you want the old name removed at once? (Single user today, so removing it costs only your own shell profile.)

## 7. What changes in openspec-ui (the shape of the change)

Code
- `config.py`: `graph_store_binary` becomes `store_command` (and `store_dir`, optional); read `OPENSPEC_UI_STORE_COMMAND`, `OPENSPEC_UI_STORE_DIR`; fall back to `OPENSPEC_UI_GRAPH_STORE`.
- `roadmap.py`: `locations --json` gets `--store <dir>` when the setting is set; error and hint texts built from the configured command's name (`os.path.basename`), not the literal `graph-store`. `REQUIRES` mentions both settings.
- `chat.py`, `console_page.py`, `chat_panel.py`, `chatlog.py` docstring: same, take the name from settings or the tool object. The two UI modules have no settings object today; the engine API already returns the repo list, so the hint text should come from the API payload (**the page stays free of rules**, per the project's own rule) or be generic ("register the repo with the store tool").
- `app_settings.py` / Settings page: show *store command, its version, checkout* beside the existing "Coding agents" block. Read-only. (The Settings page accepts only its listed values and no program paths; showing is fine, **choosing a command on the page would break that rule, so it stays an environment setting.**)

Tests: the stub binary (`tests/roadmap_stub.py`) must accept and record `--store`; new cases for the alias, for hint text with a custom command name, and for `--store` being passed. `test_roadmap_api.py:45-46` pins the old default and name.

Docs: README (Quick start and Configuration table), `docs/DEV/console-design.md` mentions, `config.yaml` context (`graph-store` in the Stack paragraph). Per the project rule, `config.yaml` is only edited when the change is applied.

Specs (candidates, to confirm in the proposal)
- `roadmap-api`: "Engine lists selectable repos" currently says "registered OpenSpec stores". Add requirements: the engine runs the configured store command; a configured checkout is passed to it; a missing command gives an error that names the setting.
- `app-settings`: the page shows the store command, version and checkout, read-only.

State: none in the database. Command and checkout are environment settings (like `OPENSPEC_UI_BIND_HOST`), the roadmap files stay in git, so nothing here touches Alembic.

Checkpoints: no change. Nothing new waits for a developer answer.

## 8. What belongs to the tooling store, not this change

A second change, in the tooling's own store (`graph-store` today, `openspec-store` once the public repo is the home), for the tool:

1. `OPENSPEC_STORE_DIR` (and the same precedence everywhere): `--store` > env > registered tooling store's parent.
2. Optionally install a deprecated `graph-store` alias command, so old scripts keep working.
3. A `capabilities` or `--version`-based contract, so the Console can say "needs openspec-store >= x" rather than guess from "No such command" (`roadmap.py:_exec` does that guess today).
4. Rename leftovers (skill name, store id) are already done in the local public copy.

This change **does not depend on any of them**. It works with the tool as installed. If (1) arrives, `OPENSPEC_UI_STORE_DIR` stays useful because it is explicit and per engine.

## 9. Overlap with work in flight

- `add-change-worktrees` (18 tasks, none done, edited today) lists "worktrees for `graph-store`" as out of scope and refers to `OPENSPEC_UI_WORKTREE_DIR`, which **the tool also reads** (`locations.CLONE_DIR_VAR`) to clone URL repos. Unaffected, but the word "graph-store" in that proposal will be out of date; no edit needed now.
- `add-console-actions` (5 of 6 tasks done): touches `console_page.py` and `chat.py`, two files this change also edits. Finish and archive it first, or expect merge noise. The working tree already holds uncommitted batch-apply code in the same files.

## 10. Migration for your machine (when you choose to switch)

```
 1. pip install -e ~/openspec/openspec-store/openspec_store     # the new command, in the engine's environment
 2. openspec store register ~/openspec/openspec-store/openspec_store --id openspec-store     # its own store
 3. export OPENSPEC_UI_STORE_COMMAND=openspec-store
    export OPENSPEC_UI_STORE_DIR=~/openspec/graph-store          # keep reading the private stores
 4. restart `openspec-ui serve`; Settings shows command, version and checkout; the picker still has 19+ repos with code folders
 5. later: openspec-store install-skill --force, retire the old graph_store/ tooling from the private repo
```

Rollback is unsetting the two variables.

Caveat found while reading: the old store id `graph-store` and the new `openspec-store` are both in OpenSpec's global registry at that point, so the picker lists both. Harmless (the old one has no code folder after step 5), but visible.

## 11. Risks

| Risk | Mitigation |
|---|---|
| Wrong checkout, quiet loss of code folders | Show command, version and checkout on the Settings page; `README` says to set the directory |
| Old shell profiles still set `OPENSPEC_UI_GRAPH_STORE` | alias read as fallback; documented |
| Tool and engine versions drift | version shown; contract check is a tool-side follow-up |
| Hint text drifts from the real command name | built from the configured command, with a test |
| Streamlit gets logic | hint text comes from the API payload, not from page code |

## 12. Open questions for you

1. **[decide 1]** Unset checkout: tool guesses, with the Settings line (recommended) or a low-count warning?
2. **[decide 2]** Keep `OPENSPEC_UI_GRAPH_STORE` as an alias for one release, or drop it now?
3. **[decide 3]** Flip the default to `openspec-store` in this change, or in a later one after you have switched? (Recommended: later. This change stays behaviour-neutral until you set the new variables.)
4. **[decide 4]** Should the Settings page only *show* the command and checkout (recommended), or also offer to choose a checkout folder? Choosing breaks "no program paths or addresses on the page".

## 13. Suggested slicing

```
 this change (ui store):       store command + store dir settings, messages, Settings display, tests, README
 tooling change (tool store):  OPENSPEC_STORE_DIR, optional graph-store alias, capabilities, version contract
 later (ui store):             flip the default command once the public repo exists and your machine is switched
```

Proposal, design, specs and tasks are not written yet. They follow once the four decisions above are settled.
