# Design

## Context

The engine runs `claude -p` for fixed stages in per-run worktrees. The Roadmap page already lists and renders a repo's work, and OpenSpec files may live in a store outside the code folder. The user signs in to Claude Code with a subscription; per Anthropic's help article (updated 2026-10-07), `claude -p` and the Agent SDK then draw on subscription limits, and API billing applies with an API key.

## Goals / Non-Goals

**Goals:** explore and plan from the page as in the terminal; nothing lost when the engine restarts.

**Non-Goals:** action buttons and recorded decisions (next change); a production chat UI.

## Decisions

**Two runners behind one interface, `claude -p` by default** (`OPENSPEC_UI_RUNNER=cli|sdk`). The SDK is an optional extra. API-key variables are removed from the agent's environment. The first tasks verify both.

**Permissions and questions.** Calls the user's settings already allow run; anything else, and the agent's questions, wait for an answer in the chat. The SDK runner uses `can_use_tool`. The `claude -p` runner starts Claude Code with `--permission-prompt-tool`, naming the one tool of a small stdio MCP server of ours, which passes each request to the runner over a private Unix socket and returns the answer. No new dependency, and the helper does not go through the HTTP API. "Allow for this session" means the same tool with the same command or file, held in memory. Stopping a turn or restarting the engine denies what was pending; a turn waits as long as the user takes.

**Work in the real checkout.** `cwd` is the code folder and the store folder is an added directory. The old console keeps its worktrees until it is removed.

**Sidebar chat.** The list and document panes keep their layout; a dialog would close on rerun while the agent works.

**No git controls.** The page never asks for or stores git credentials. The agent can run git when the user asks, with the machine's own setup, like any other command under the permission settings.

**The current phase is derived, never stored;** each turn's record keeps the phase it was sent in, for later reports. One conversation per repo, with a button to start a new one; each message carries the selected change and phase.

**The engine owns turns; the page polls** with a timed fragment. One turn per repo; different repos may run at once.

**Where state lives.** Git and `openspec/`: artifacts. Database: sessions (repo, agent session id), events and turn usage; SQLite at `~/openspec/openspec-ui.sqlite3` by default, `~` expanded and the folder created. An old `openspec-ui.db` is not read or moved.

**Code locations come from `graph-store`** through a command, like roadmaps.

## Spike results

Run on 2026-12-22 with Claude Code 2.1.356 and `claude-agent-sdk` 0.2.203, in a throwaway repo with a second folder standing in for a store, API key variables removed.

| Check | `claude -p` | Agent SDK |
|---|---|---|
| Subscription sign-in | yes | yes |
| `/openspec-explore` runs | yes | yes |
| Added folder writable once permitted | yes | yes |
| Permission request reaches us, denial stops the call | `--permission-prompt-tool` naming a tool of a small stdio MCP server | `can_use_tool` callback |
| Agent question and answer | same tool: allow, with `answers` added to the input | same callback |
| Resume a session | `--resume <id>` | `resume=<id>` |

**Billing was confirmed** by `apiKeySource: none` in each session's init event, `claude auth status` showing a claude.ai Pro sign-in, and rate-limit events naming the five-hour subscription window with no overage use.

**For both:**
- Without a permission host, a call the user's settings do not allow is refused and listed in the result's `permission_denials`, and `AskUserQuestion` is not offered. With no allow rules in the settings, that refuses file writes and `openspec` commands.
- The user's hooks run, and `ANTHROPIC_MODEL` from the shell overrides the settings' model. A retired model name there fails the turn with a message naming it, so the chat must show agent errors as they are.
- The SDK was given `cli_path` (the installed `claude`), the `claude_code` system prompt preset and `setting_sources` user, project and local, to behave like the terminal.

## Risks / Trade-offs

- [The agent can change anything the user allows] -> prompts, loopback only; Accept All is the user's opt-in, off by default, per conversation, logged and shown, and skips calls whose text looks destructive (a precaution that can miss, not a guard).
- [An agent allowed to run `curl` could call the local answer route itself] -> it needs that permission first; the prompt shows the whole command; README says to read it.
- [The user's settings allow more than expected] -> the Console follows them, as the terminal does.
- [A web page calling the local engine] -> host-name check and no cross-origin access.
- [Terminal and Console edit one repo] -> the page reads files after each turn.
- [Token counts are not savings] -> recording them now gives the later analysis data; it still needs something to compare with.

## Migration Plan

Add tables; the old ones stay. Rollback is reverting the commits.
