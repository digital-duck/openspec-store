# Exploration: a dashboard page and a nested page menu (2026-12-26)

For review. Nothing is designed or built yet. "Proposed" marks a recommendation, not a decision.

## Decided (Wen, 2026-12-26)

These replace what is proposed below where the two differ.

| Topic | Decision |
|---|---|
| What to take from the reference | The look and feel of its board, as an overview. Not its backend |
| Menu | A flat list: OpenSpec, Console, Chat Log, Settings. No nesting |
| Start page | The board. Old Console bookmarks are passed on |
| Source of the data | The roadmap files. They are refreshed, and the board reads them (instead of the change files directly, finding 1) |
| Running and waiting changes | Marked on the cards in the first version |
| Left out | Left to the proposal: starting work from the board, dragging, ideas, a specs view, phone access and the "By repo" layout stay out |

Checked after the review: deciding which of the 23 roadmap files are out of date takes 0.02 s, refreshing one 0.6 s. In a real browser an old bookmark opens the Console, the menu's OpenSpec link goes back to the board without bouncing, a card opens its change, and Back returns to the board.

## The question

1. Add a page that shows every repo's changes as a kanban board, like the one in [ToruAI/openspec-ui](https://github.com/ToruAI/openspec-ui) 0.3.0 (MIT).
2. Change the page menu to:

```text
OpenSpec          new: the board, as the overview
  Console         renamed from "OpenSpec Console"
  Chat Log
  Settings
```

## What the reference board does

It is a Rust server with a React frontend. It only reads, apart from its own idea notes.

| Part | Behaviour |
|---|---|
| Columns | Planning, Ready to apply, In progress, Complete. Archived is a separate toggle |
| Card | repo, change name, two lines of the proposal's "Why", task bar with `done/total` |
| Card in Planning | instead of the bar: the artifact chain (proposal, specs, design, tasks), the next one to write, what the rest wait for |
| Repo pills | one per repo with its number of active changes; one click filters |
| Tools | search (name, repo, title, summary), sort (name or progress), "Stages" or "By repo" layout |
| Live | a file watcher pushes changes to the browser |
| Other | Specs view, change details in a dialog, ideas, phone access, dark mode |

How a change gets its column:

```text
 no tasks yet                                  --> Planning
 tasks, none ticked, a needed artifact missing --> Planning
 tasks, none ticked                            --> Ready to apply
 some ticked                                   --> In progress
 all ticked                                    --> Complete
 in changes/archive/                           --> Archived
```

## What we have

- The engine already knows every repo and its store folder (`RoadmapTool.stores()`), across both checkouts.
- `zinet.openspec.reader.read_openspec` already gives changes, documents and task counts, counted as the `openspec` CLI counts them. `phase.py` uses its `parse_tasks`.
- The Console opens a change from an address (`?repo=&view=changes&item=`), so a card can link straight to it.
- The Console works on one repo at a time. There is no view across repos today.

So we need the idea and the stage rules, not the reference's code. Its Rust and React cannot be reused in a FastAPI and Streamlit app. If we do copy text or code from it, its MIT notice must go with it. README already links to it under "Related projects".

## Findings

Measured on this machine on 2026-12-26: 23 repos, 20 active changes, 110 archived.

**1. Read the files, not `roadmap.graph.yaml`.** The Console reads the generated roadmap file, which is only as new as its last refresh. The file for `ui` is from 2026-12-24 and is wrong or silent about 5 changes: 3 active ones and 2 archived since. A board built on it would mislead. Reading the change files directly took 0.07 s for all 23 repos, archive included. No cache, database table or file watcher is needed.

**2. A card can open the wrong change.** When a link names a change that is not in the roadmap file, `pick()` in `ui/console_page.py` silently shows the first change in the list. Today that would happen for `widen-accept-all-cleanup` and `add-sync-now-toggle`. The board makes such links common, so this change has to deal with it (question 2).

**3. The Console and the board use different states.** The roadmap has one state, `active`, where the board has three (Planning, Ready to apply, In progress). The Console would say "in progress" for a change the board puts in Ready to apply. They do not contradict each other on Complete, which the Console calls "ready to archive". The board needs its own `stage`, computed in the engine.

**4. The menu works, with one CSS rule.** Streamlit's menu can group pages under a heading, but the heading is not a link. A flat menu with "OpenSpec" first and the other three indented by CSS gives a clickable parent and keeps Streamlit's own highlight of the current page. Checked in a throwaway app. If a later Streamlit renames the element, only the indent is lost.

**5. Old bookmarks would break, and can be kept.** The Console is the default page, so its bookmarks look like `/?repo=ui&view=changes&item=...`. With the board as the default page they would open the board. Checked: when the address of the default page has a `repo`, passing it on to the Console with all its parameters works. The board must therefore not use `repo` for its own filter.

**6. The look is reachable in plain Streamlit.** A throwaway page with our real data gave four columns that scroll separately, bordered cards, task bars, repo pills, search and sort. Differences from the screenshot:

- The change name is the link, not the whole card. A link over the whole card would reload the page and lose the session (picked repo, typed text).
- Repo pills stay on one scrolling row when they share it with search and sort. On a row of their own they have more room.
- Markdown such as backticks must be stripped from the "Why" text, and the text must be escaped, since it comes from files.

**7. The artifact chain has two sources.** All 20 active changes use the `spec-driven` schema, and 2 are in Planning.

| Option | For | Against |
|---|---|---|
| `openspec status --json` for changes in Planning (proposed) | the CLI's own answer; right for custom schemas and skipped specs | about 0.2 s per change, so 0.4 s today; the result must be kept until the files change |
| Work it out from the files | instant | a second copy of OpenSpec's rules; wrong for a custom schema |

With the first option, a change that has tasks but lacks a needed artifact would not be noticed unless it is asked about too. In `spec-driven` only `tasks` is needed to apply, so this does not occur today.

## Proposed shape

```text
 Streamlit page            engine (FastAPI)                 files
 +---------------+  GET    +----------------------+  read   +------------------------+
 | board_page.py |-------->| /board               |-------->| <store>/openspec/      |
 | columns,      |  /board | board.py:            |         |   changes/*            |
 | filter, sort  |<--------| stage, summary,      |-------->| openspec status --json |
 +-------+-------+  JSON   | tasks, chain, counts |  chain  +------------------------+
         |                 +----------------------+
         | click a name
         v
 Console: ?repo=<repo>&view=changes&item=<change>
```

- **State:** nothing is stored. Stages come from the files on each read. Filter, search and sort live in the page's session and address.
- **Rules in the engine:** stage, summary, counts and chain, so a later React page gets the same answers. The page only filters, sorts and draws.
- **One bad repo does not empty the board:** a repo whose folder is missing or unreadable is named in a note and the others are shown.
- **Refresh:** the page asks again every few seconds and redraws only when something changed, as the chat does.
- **Decision points for the developer:** none added, none removed. The board only reads.

**First version (proposed):** four columns, cards, the chain in Planning, repo pills with counts, search, sort by name or progress, an Archived toggle, the menu, and the bookmark redirect.

**An addition the reference cannot have (proposed):** mark a card whose change has a turn running or waiting for an answer. The engine already knows this, and it turns the overview into a place to see what needs you.

**Left out (proposed):** starting Apply or Archive from the board, dragging cards, ideas, a specs view (the Console has one), phone access, the "By repo" layout.

## What it touches

| Where | What |
|---|---|
| `src/openspec_ui/board.py`, `api.py`, `ui/client.py` | new: the board's data, `GET /board`, its client method |
| `src/openspec_ui/ui/board_page.py` | new: the page |
| `src/openspec_ui/ui/app.py` | menu, default page, bookmark redirect |
| `src/openspec_ui/ui/console_page.py` | heading "Console"; a link to a change that is not in the roadmap |
| `tests/` | new board tests. `test_ui_console.py` and others start `app.py` and expect the Console first, so their setup changes |
| `README.md`, `docs/DEV/console-design.md` | page list, addresses |
| Specs | new capability for the board; `roadmap-page` changes for the link behaviour |

The summary ("Why" as plain text) and the stage could later move to `zinet`, so other tools share them. Proposed: keep them in the engine for now, since a `zinet` release would have to come first.

## Risks

- **Tests:** changing the default page affects most page tests. It is mechanical, but it is the largest part of the diff outside the new page.
- **Many cards:** Archived adds 110 cards. Show it only when asked for, newest first, with a limit.
- **CSS on Streamlit's internals:** same kind of dependence as `LINK_STYLE` today.

## Questions for review

1. **Is the board the page that opens first?** Proposed: yes, with old Console bookmarks passed on. The other choice is to list it first but keep the Console as the start page.
2. **What should a card do when its change is not in the roadmap file yet?**
   - a. The Console says so and offers Refresh (proposed: reading still never writes a file).
   - b. The click refreshes that repo's roadmap first. One click fewer, but opening a link then writes `roadmap.graph.yaml` in the store.
3. **Mark running and waiting changes on the cards in the first version?** Proposed: yes.
4. **Is the "Left out" list right?** In particular the "By repo" layout and starting work from the board.
