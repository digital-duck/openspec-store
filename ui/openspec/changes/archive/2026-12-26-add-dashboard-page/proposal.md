# Proposal

## Why

The Console shows one repo at a time, so nobody can see at a glance what is being planned, what is ready to apply, what is under way and what waits to be archived across all repos (23 today). An overview board answers that on one page, and shows where the agent is working or waiting for the developer.

## What Changes

- **New page "OpenSpec"**, a kanban board of every registered repo's changes in four columns: Planning, Ready to apply, In progress, Complete. Its look follows the board of [ToruAI/openspec-ui](https://github.com/ToruAI/openspec-ui); none of its code is used.
- **Cards** show the repo, the change name, two lines of the proposal's "Why" and the task progress. A change in Planning shows which artifacts are written and which is next.
- **Running and waiting marks:** a card says when the agent is working on its change or waits for an answer.
- **Overview tools:** repo pills with counts, search, sort by name or progress, and an Archived switch.
- **A card's name opens the change in the Console.**
- **Roadmap files are kept fresh by the board:** opening it refreshes the roadmap file of each repo whose OpenSpec files changed since, and the board shows what those files say. It checks again while it is open.
- **Page menu:** a flat list of OpenSpec, Console (renamed from "OpenSpec Console"), Chat Log and Settings. The board opens first; an old Console bookmark still opens the Console.
- **Fix:** a link to a change the Console does not list says so. Today it silently shows another change.

**Developer decision points:** none added, changed or removed. The board starts no agent and answers nothing for the developer.

**Out of scope:** starting Apply or Archive from the board, moving cards by hand, planned changes that exist only in `milestones.yaml` (the Console's Milestones view shows them), ideas, a specs view, phone access, a "By repo" layout, and turns run by a terminal or by a second engine.

## Capabilities

### New Capabilities
- `change-board`: the overview of all repos' changes by stage, how fresh it is, and how it leads to the Console.

### Modified Capabilities
- `roadmap-page`: a link to a change that is not listed is reported instead of showing another change.

## Impact

- Engine: new `src/openspec_ui/board.py`; `roadmap.py` (refresh when out of date), `chat.py` (which changes have a turn), `api.py` (`POST /board/refresh`).
- Pages: new `ui/board_page.py`; `ui/app.py`, `ui/client.py`, `ui/console_page.py`.
- Tests: page tests that start the app now start on the board, so their setup changes.
- Docs: `README.md`, `docs/DEV/console-design.md` section 14.
- Store checkouts: opening the board can change `roadmap.graph.yaml` files, which are tracked in git. They are generated, and an agent turn already rewrites them.
- No database change, no new dependency.
