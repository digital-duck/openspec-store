# Design

## Context

Code repos in openspec-store hold only a `store:` pointer. `openspec list --json` run inside a repo reports the resolved root, and `openspec store list --json` lists registered stores. `zinet.openspec` builds the roadmap from a root.

## Goals / Non-Goals

**Goals:** one resolution rule for store ids and paths.

**Non-Goals:** any logic about artifacts or progress.

## Decisions

**Resolution.** A `--repo` value that is a registered store id means that store; otherwise it is a path, and the root is what `openspec list --json` reports there. No root is an error; the command never creates one. Alternative, reading `config.yaml` ourselves, would duplicate OpenSpec's precedence rules.

**Thin command.** Resolve, ask zinet for the text, replace the file atomically with a header comment saying it is generated and naming the repo. Nothing environment-specific goes into it.

**State** lives in git files (`milestones.yaml`, `roadmap.graph.yaml`); no database.

## Risks / Trade-offs

- [The file goes stale] → regenerate on demand; consumers show its modification time.
- [A generated file conflicts in git] → deterministic text; resolve by regenerating.

## Migration Plan

Needs zinet 0.4.0 first. Additive; the files can be deleted.
