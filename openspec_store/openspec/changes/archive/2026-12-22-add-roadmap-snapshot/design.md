# Design

## Context

`openspec-store roadmap` resolves a repo, gets the text from zinet and replaces `openspec/roadmap.graph.yaml`. Both `openspec` and zinet read every folder under `changes/archive/` as an archived change, so history cannot live there.

## Goals / Non-Goals

**Goals:** browsable history that survives without git.

**Non-Goals:** retention rules; a snapshot index.

## Decisions

**Location.** `openspec/roadmaps/<YYYY-MM-DD>-<name>.graph.yaml` in the repo's own OpenSpec root, so each repo's history stays with it. Alternatives: under `changes/archive/` (appears as a fake change); one central folder (separates history from its repo).

**Taken on request.** The user snapshots when a milestone is finished or its scope changes. A copy on every refresh would pile up near-identical files.

**Same content as the current file**, from one build, so the two cannot differ. The date is in the file name and the name is kebab-case. Existing snapshots are refused, not replaced.

**State** is files in git; no database.

## Risks / Trade-offs

- [Links to `.md` files go stale once changes are archived and move] → accepted; states, tasks and progress are stored in the snapshot itself.
