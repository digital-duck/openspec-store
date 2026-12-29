# Exploration: parallel sessions (2026-12-23), the starting point of this change

## The question

Should the app limit parallel sessions? Opening it in ten browser tabs may cause contention, race conditions and load. How many parallel `claude` sessions does a subscription allow?

## Findings

**Tabs are not agents.** The engine holds one conversation and at most one running turn per repo; tabs are views onto it. So the thing to limit is running turns, not tabs or page requests (the app serves only this machine).

**Subscription.** No published number for parallel Claude Code sessions was found. Third-party guides describe a usage allowance over five-hour and weekly windows, shared with Claude chat, so parallel turns use it up proportionally faster. Neither point is confirmed by Anthropic; `/usage` in Claude Code shows where one stands.

**What can collide**

| Case | Protected today? |
|---|---|
| Two tabs send to the same repo | yes, the second is refused |
| Two tabs answer the same permission prompt | yes, only the first counts |
| Turns in many repos at once | no cap: one `claude` process each |
| Two repo entries pointing at one code folder | no: two agents could edit it together |
| A terminal session in the same folder | no, and the Console cannot see it |
| Agents in different repos committing to `graph-store` | no |
| An idle tab while another starts a turn or turns on Accept All | it is stale until something is clicked |

The last matters most for safety: a tab can show Accept All off while it is on.

**Load.** This machine has 8 cores and 46 GB; running `claude` processes averaged about 290 MB. Tests and builds that agents start would cost more. Each tab watching a turn re-reads the whole conversation every second, which grows as it gets longer.

**Not checked.** Whether `graph-store` writes `roadmap.graph.yaml` atomically, which matters when a turn ends while another tab refreshes the same roadmap.

## Direction

1. Cap running turns across repos (3 by default); refuse, do not queue.
2. One turn per code folder, not only per repo name.
3. Idle tabs notice what happened elsewhere.
4. Fetch only new messages while watching a turn.

Left to the user: terminal sessions in the same folder, and commits to `graph-store` from several repos.

## Sources

- https://opencomputer.dev/blog/claude-code-usage-limits/
- https://aq.dev/guides/claude-code-usage-limits-explained/
