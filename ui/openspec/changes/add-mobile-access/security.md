# Security: add-mobile-access

## Assessed by

- Agent and model: Claude Code, Claude Sonnet 5.6 (claude-sonnet-5-6)
- Date: 2026-12-28

## What was considered

A phone as one more device that opens the pages over the private network; answering permission requests on a small touch screen; the documented way to reach the pages. No change to the engine, the database, sign-in, secrets or dependencies. The Console has no login of its own, and whoever can open the pages can run commands through the agent.

## Risks

| Score | Risk | What is affected | What is done about it |
|---|---|---|---|
| Medium | A lost or borrowed unlocked phone that is on the private network opens the Console and runs commands | The server or desktop running the Console, its repos and history | Documentation says to use a screen lock and how to remove the phone from the private network (task 4.1) |
| Medium | A request is allowed by a mistaken tap, or without the whole command having been read | The repos the agent works in | The command is shown in full and wraps; answer buttons are spaced apart; scenario in `mobile-access` (tasks 3.1, 3.2) |
| Low | To reach the Console from the phone, the pages are published to the internet | Everything the Console can reach | Documentation names private-network publishing only and keeps the engine on loopback (task 4.1); `hosted-console` already forbids an internet port |
| Low | Accept All is switched on by a mistaken tap | The repos the agent works in | The warning shown while it is on stays; destructive commands still wait |

No High or Critical risk, so no `security-<topic>` change was created.

## Not examined

The private-network product and its account security, the phone's browser and operating system, and Streamlit's own handling of requests behind a proxy.

## Reviewed by

- Name and role:
- Date:
- Comments:
