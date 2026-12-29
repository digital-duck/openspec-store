# work-graph/gap-analysis Specification

## Purpose

Defines how an area pack's expectations are evaluated against the built graph to report gaps: which nodes can have gaps, how expectations are narrowed, and what each gap carries.

## Requirements

### Requirement: Gaps come from the area pack's expectations
`find_gaps` SHALL evaluate each expectation of a node's area pack against the graph: a node in the expectation's
stage that has no edge of the required relation, in the expectation's direction (default `in`), SHALL yield one gap
carrying the node, label, project, area, stage, needed relation, message and source file. Gaps SHALL be sorted by
area, message, then label.

#### Scenario: Requirement with no test
- **WHEN** a `develop` requirement node in the `spec` stage has no incoming `verifies` edge
- **THEN** the result holds one gap for it with the pack's message

### Requirement: Only knowledge nodes can have gaps
Stage and project nodes, nodes of an area the workspace does not load, and nodes of a structural kind SHALL NOT yield
gaps. When an expectation names `kinds`, only nodes of those kinds SHALL be checked.

#### Scenario: Domain nodes outside any pack
- **WHEN** a node has an area that is not one of the workspace's packs
- **THEN** it yields no gap

### Requirement: Expectations can be narrowed
An expectation SHALL skip a node whose source file matches its `exclude` globs, whose file holds fewer symbols than
`min_symbols`, or that was extracted by an LLM unless the expectation sets `include_llm`.

#### Scenario: LLM-extracted item
- **WHEN** a node has `origin: llm` and the expectation does not set `include_llm`
- **THEN** the node yields no gap
