# Design

## Context

`p_openspec` both parses markdown and builds nodes. `p_graflang` takes every `*.graph.yaml`, although zinet graphs use the same suffix.

## Goals / Non-Goals

**Goals:** identical graph output for OpenSpec content.

**Non-Goals:** using zinet's roadmap module.

## Decisions

**Keep node building here.** Only reading moves. Ids, edges and warnings stay, so existing references remain valid.

**Task counting follows the `openspec` CLI.** zinet counts any list item with a box (`*`, `+`, `1.` as well as `-`, and a marker other than `x` is open); work-graph counted only `- [ ]` and `- [x]`. So task counts can rise for files with other markers, and now agree with the CLI. The fixtures' output is unchanged.

**Detect GraphLang by content.** A file with a top-level `workflow` mapping is a GraphLang graph, the rule zinet documents for telling the formats apart. A zinet graph (`primitives`, `concepts` or `applications`) is skipped. Anything else, including unparseable YAML, is handled as before. Alternative, excluding the name `roadmap.graph.yaml`, would miss other zinet graphs.

**State:** unchanged; everything is derived from files.

## Risks / Trade-offs

- [Output changes unnoticed] → compare the built graph of the existing fixtures before and after.
