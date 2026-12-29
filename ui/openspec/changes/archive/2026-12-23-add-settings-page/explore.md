# Exploration: a Settings page (2026-12-23)

Notes from exploring the whole idea. Only step 1 below is in this change; the rest is not decided or designed.

## The request

A Settings page to control OpenSpec UI: (1) which AI agent (Claude Code, OpenCode, Pi, Codex, ...), (2) for Claude Code, `claude -p` or the Agent SDK, (3) provider and models.

## Steps

| Step | Change | What it gives |
|---|---|---|
| 1 | `add-settings-page` (this) | runner, model, effort, sign-in status, detected agents |
| 2 | `add-claude-providers` | API key, Bedrock, Vertex, or an Anthropic-compatible local model (Ollama) |
| 3 | `add-acp-runner` | other agents through one protocol, after a short trial |

## Other agents

- The Agent Client Protocol (ACP) lists OpenCode (`opencode acp`), and Codex, Claude and Pi through adapters. It has a `session/request_permission` request. Read from search results, not from each agent's docs; check before relying on it.
- On this machine: `claude` 2.1.356, `gemini` 0.49.0, `ollama` 0.40.16. `codex`, `opencode` and `pi` are not installed.
- Gemini CLI stopped serving individual accounts in June 2026; its successor Antigravity CLI reportedly has no ACP.
- `openspec init --tools` supports many tools (claude, codex, opencode, pi, ...). Supporting a tool there does not mean the Console can run it.

## What another agent must satisfy

- **Ask before acting.** Each agent's own settings decide whether it asks. No built-in approval step was found for Pi, only third-party extensions. An agent that cannot ask must not be offered.
- **Questions to the user** use Claude Code's `AskUserQuestion`; elsewhere they would likely be plain text.
- **Workflow buttons** send Claude Code's `/openspec-...` commands; each agent needs its own wording and skills installed.
- **The destructive-call check** reads Claude Code's `Bash` input and would need adapting.
- **Sessions** of one agent cannot be resumed by another.
- Trial questions: does it ask, can it resume, does it report tokens and the model, do the OpenSpec skills run?

## Providers and safety (step 2)

- Subscription sign-in stays the default; API key variables are stripped today. Another provider is an explicit choice with its billing shown.
- The engine has no login, so keys, addresses and program paths are never typed into the page: an agent allowed to run `curl` could redirect itself. Providers are defined in a file the user edits; the page picks among them.

## Sources

- https://agentclientprotocol.com/get-started/agents
- https://github.com/agentclientprotocol/registry
- https://developers.openai.com/codex/app-server.md
- https://unpkg.com/@earendil-works/pi-coding-agent@0.83.0/docs/rpc.md
- https://pi.dev/packages/pi-permission-system?name=permission
- https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
