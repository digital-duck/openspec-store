# Design

## Context

See `proposal.md` for why, and `explore.md` for the measurements. What shapes the approach:

- `RoadmapTool.read` starts a subprocess per repo (`--print-path`), too slow for 23 repos. `RoadmapTool.stores` already knows each store's folder.
- Refreshing one roadmap takes about 0.6 s, loading all 23 files 0.3 s, and comparing file times in all stores 0.02 s.
- The page's HTTP client gives up after 15 s. After a fresh clone every roadmap can be out of date at once.
- The roadmap file holds each change's state, task counts and document paths. It holds no summary and no artifact chain.
- `GET /roadmap` must not write (`roadmap-api`), and stays that way.

## Goals / Non-Goals

**Goals:**
- One source for the board and the Console: the roadmap files.
- All rules in the engine, so a React page could draw the same board from the same answer.

**Non-Goals:**
- A file watcher or push to the browser.
- Changes to `openspec-store` or `zinet`.

## Decisions

```text
 board_page.py --POST /board/refresh--> board.py
                                          |-- RoadmapTool.refresh_stale() --> openspec-store roadmap (only stale repos)
                                          |-- load roadmap.graph.yaml     --> state, tasks, documents
                                          |-- proposal.md                 --> summary
                                          |-- openspec status --json      --> chain, Planning only
                                          +-- ChatService.active()        --> running, waiting
```

**One endpoint, `POST /board/refresh`.** It refreshes what is stale and returns the board, as `POST /roadmap/refresh` does for one repo. It is a POST because it can write. Alternative: a GET for reading beside it. Rejected: the page would always call both.

**What counts as stale.** A repo's fingerprint is the path, size and modified time of every file and folder under `openspec/changes` and `openspec/specs`, plus `milestones.yaml`. Folders are included so that deletes and moves count. The engine keeps, per repo, the fingerprint taken just before the last refresh, and refreshes when the current one differs. On first sight after a start it compares modified times with the roadmap file's instead. Taking the fingerprint before the refresh means a file saved during it is noticed the next time. A failed refresh keeps its fingerprint and its reason too, so it is not retried until a file changes. `RoadmapTool.refresh` and `snapshot` record the fingerprint as well, so a turn's own refresh is not repeated.

**Refreshes run four at a time**, each under the existing per-repo lock, through the store command as today. That is about 4 s when all 23 are stale. The page's call gets a 60 s limit of its own. Alternative: write the file in the engine with zinet's `roadmap_text`, which is faster. Rejected: the store command owns that file and its rules.

**Loading.** `board.py` takes the file's path from the store's folder and keeps the loaded content until the file's modified time changes. The list of repos may be up to 60 s old for the board, so an open page does not run `locations` at every check. `RoadmapTool.stores` gets an optional maximum age for this; other callers keep 3 s.

**Stage** comes from the roadmap's state and task counts:

| Roadmap state | Tasks | Stage |
|---|---|---|
| `active` | total 0 | `planning` |
| `active` | done 0 | `ready` |
| `active` | some done | `in_progress` |
| `complete` | | `complete` |
| `archived` | | `archived` |
| `planned` | | left out |

**Summary.** The first paragraph under "Why" in the proposal, as plain text without markdown marks, cut at a word near 240 characters. The path comes from the roadmap file, so it goes through the same guard as other documents (`_markdown`). Archived changes get none, which avoids reading 110 proposals.

**Artifact chain.** `openspec status --change <name> --json`, run in the store's folder, for changes in Planning only (0.2 s each, 2 today). The answer is kept until the repo's fingerprint changes. Names are checked with the pattern in `phase.py` first. A failure means no chain on that card. Alternative: work it out from the documents. Rejected: it would copy OpenSpec's rules and be wrong for custom schemas.

**Running and waiting.** `ChatService.active()` returns `{repo, change, waiting}` for each running turn from the engine's memory. In a repo without worktrees the conversation belongs to the repo, so the change is the one selected when the turn was sent (`live.asking`). It is read on the event loop; the file work runs in a thread.

**Answer:**

```json
{"changes": [{"repo": "ui", "change": "add-x", "stage": "in_progress",
              "tasks": {"done": 5, "total": 8}, "summary": "...", "artifacts": null, "archived_on": null,
              "agent": "waiting"}],
 "stores": {"ui": "graph-store"},
 "stages": [{"id": "planning", "label": "Planning"}],
 "other_turns": [{"repo": "qigong", "change": null, "agent": "running"}],
 "problems": [{"repo": "momagrid", "reason": "..."}]}
```

`stores` names each repo's checkout when there are several, so that a card links to the same address the Console writes. Found in a browser: when the Console adds the store itself, Back returns to the shorter address and the Console moves forward again.

`other_turns` holds the turns that no card shows: those with no change selected, and those for a change without an open card (planned, or just archived), so a running agent is never hidden.

**The page** (`ui/board_page.py`) filters, searches, sorts and draws. That is presentation, and a React page would do the same in the browser.

- Top row: repo pills (`All (20)`, then one per repo with cards, wrapped; counts are in parentheses, as in the column headings). Second row: search, Store (only with several stores: `openspec-store` first and picked at first, the other stores, then All), sort, Clear, Archived. Clear empties the search and puts the store and sort back, and leaves the repo and Archived alone. The sort and store choices are narrow; the search takes the rest. The store choice narrows the repo pills and their counts, so it is read before them.
- Four columns that scroll on their own, and a fifth for Archived when it is on. A card is a bordered container with a coloured dot and the repo, the name as a link, two lines of summary, then the task bar or the chain. Each stage has its own icon and each mark has words, so colour is never the only sign.
- Text from files is escaped before it goes into HTML.
- The name is a Streamlit page link, not an HTML link over the whole card: an HTML link reloads the page and loses the session.
- The whole board is a fragment that runs every 10 s, so an error clears by itself too. The choices are kept beside the widgets, so they survive a check and a visit to the Console.
- Filters are kept in the session only. The board never puts `repo` in its own address, since that is what marks an old Console bookmark.

**Menu and start page.** `ui/app.py` lists four pages at one level with the board as the default. When the default page is opened with `repo` in the address, it switches to the Console and passes all parameters on. Checked in a browser: picking OpenSpec in the menu drops the Console's parameters, so it does not bounce back.

**Unlisted change.** `pick()` in `console_page.py` falls back to the first entry when the address names an unknown one. For changes it will return nothing and show the message. That fallback is also what makes picking another repo work, because the old repo's entry stays in the address; the Repo dropdown will drop it, as the Store dropdown already does.

**State:** changes, tasks and documents live in the repos' `openspec/` files, and the roadmap files are generated from them. Fingerprints, loaded roadmaps and chains are in the engine's memory and can be rebuilt. Nothing is added to the database.

**React swap:** nothing blocks it. The answer carries stages, labels, counts and marks.

## Risks / Trade-offs

- [Opening the board changes tracked `roadmap.graph.yaml` files] -> only for repos whose files changed; the content is generated and an agent turn already writes it.
- [A pull or clone gives files new times, so many repos look stale once] -> one round of refreshes of a few seconds; the content does not change.
- [Two engines on the same stores refresh the same file] -> the store command replaces the file in one step, so a reader never sees half of it.
- [A second engine's turns are not marked] -> stated as out of scope; running turns live in each engine's memory.
- [An engine older than the page has no `/board/refresh`] -> the page says to restart `openspec-console serve`.

## Migration Plan

Restart the engine and the pages. Old bookmarks keep working. To go back, install the earlier version; nothing stored has changed.
