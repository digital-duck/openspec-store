# Design

## Context

See `add-agent-console`: runners, sidebar chat, permission prompts, log and registered repos exist.

## Goals / Non-Goals

**Goals:** the whole workflow up to archive from one page; flexible gates.

**Non-Goals:** reports and export; making the terminal follow `decisions.yaml` (later, in the `graph-store` skill).

## Decisions

**Buttons build prompts** from the skill, change and store; the engine owns the text and the chat shows it.

**One decisions file per OpenSpec root,** beside `milestones.yaml`. A folder of files per change would conflict less but scatters approvals. The engine is the Console's only writer and rewrites the file atomically, keeping existing entries.

**One document per approval.** An entry names a single document and its fingerprint; there is no bulk action in the page or the route.

**Blocking is the question itself.** The question is recorded as pending and the turn waits. After a restart it is still pending and the answer is sent as the next message of the resumed session. The agent is told not to edit entries; this is a rule, not a lock.

**Document actions above the text,** as link-styled controls, so a long document does not hide them.

**Where state lives.** Git and `openspec/`: artifacts and `openspec/decisions.yaml`, left for the user to commit. Database: the log.

## Risks / Trade-offs

- [A restart while the agent waits] -> the decision stays pending; the permission request is denied.

## Migration Plan

No data migration. Rollback is reverting the commits.
