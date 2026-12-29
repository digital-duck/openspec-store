# Design

## Context

See proposal.md. The report, its formats and its rules are in change `add-evidence-report` of the `openspec-store` store, which this change needs installed.

## Goals / Non-Goals

**Goals:** the switch, running and showing the report, and one audit of archived work.

**Non-Goals:** a second implementation of the report's rules in the Console.

## Decisions

**The switch.** `test_evidence:` in the settings file, a list of repo names, set on the Settings page through `PUT /settings`; Streamlit only shows the choice. A React page would use the same endpoint.

**How the agent learns of it.** The engine adds a fixed text to the Console note of the turn. Alternative: rules in a store's schema. Rejected: they would not follow the switch and would be repeated per store. Consequence: work in a terminal is asked only when the developer asks.

**Showing the report.** The engine reads `evidence.md` from the change's folder, open or archived, behind the same guard as other documents, and returns it as a field of its own, so it gets no fingerprint or approval. It is read live, so no roadmap refresh or `openspec-store` change is needed. The page adds it to the `review` tab. Alternative: the `verify` tab. Rejected: that is a checklist the developer signs off, and a generated report does not belong under a signature.

**Running the report.** The button calls `POST /evidence` with the repo and change. The engine checks both, then runs the configured store command (`evidence --repo <repo> --change <change>`) without a shell, as it does for roadmaps; `--repo` is the worktree's path when the change has one. The page only asks and then redraws. The button does not depend on the switch, since a report the developer asks for should just run. Alternative: send it to the agent as a chat message. Rejected: it costs a turn and the command needs no judgement. A React page would call the same endpoint.

**Backfill.** IDs and `TEST` lines go straight into the `change-board` main spec, as no behaviour changes. A test is cited only if it checks the scenario's THEN step. Known weak rows: No tasks yet, Running, Waiting, Console agrees, Clear, Back to the board.

**State.** The switch is in the settings file; links and `evidence.md` are in git. Nothing is added to the database.

## Risks / Trade-offs

- [The agent cites a test loosely to close a gap] → the text says to leave the gap open instead; the developer samples.
- [An installed `openspec-store` without the command] → require the new version.
