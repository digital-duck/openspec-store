# openspec-store/search-ui Specification

## Purpose

TBD - created by archiving change openspec-store__add-search-ui. Update Purpose after archive.

## Requirements

### Requirement: Search page over the store
The `openspec-store ui` command SHALL serve a read-only page that searches the store's knowledge graph and shows results with their kind, repo and text.

#### Scenario: Page starts on the registered store
- **WHEN** a user runs `openspec-store ui` on a machine with the store registered
- **THEN** a Streamlit page opens on that store's graph
- **AND** it shows counts of capabilities, requirements and scenarios per repo

#### Scenario: Missing optional dependencies
- **WHEN** `openspec-store ui` runs without streamlit or workgraph installed
- **THEN** it exits with a message naming `pip install openspec-store[ui]`
- **AND** it does not print a traceback

### Requirement: Graph built from the store on demand
The page SHALL build the graph from the store folder with the `openspec` pack, and rebuild it when the store has changed since the last build.

#### Scenario: Store changed since last build
- **WHEN** a spec file in the store is newer than the cached graph
- **THEN** the page rebuilds before searching
- **AND** it shows the build time

#### Scenario: Build fails
- **WHEN** the build raises an error
- **THEN** the page shows the error text and the last good graph, if any, stays searchable

### Requirement: Fused keyword, fuzzy and semantic ranking
The page SHALL rank results by reciprocal-rank fusion of keyword, fuzzy and semantic searches, and let the user switch each one off.

#### Scenario: Meaning without shared words
- **WHEN** a user searches "what happens when the yaml is broken"
- **THEN** the scenario "Malformed YAML" is among the top results

#### Scenario: Typo
- **WHEN** a user searches "capabilty gaps" (misspelled)
- **THEN** results include the gap-analysis capability
- **AND** keyword search alone would not have matched `capabilty`

#### Scenario: Embeddings unavailable
- **WHEN** no Ollama or sentence-transformers backend is reachable
- **THEN** semantic ranking falls back to lexical similarity
- **AND** the page says which backend produced the ranking

### Requirement: Durable knowledge first
The page SHALL show capabilities, requirements and scenarios by default and include changes, deltas, tasks and designs only when the user asks for history.

#### Scenario: Default results
- **WHEN** a user searches without changing options
- **THEN** every result is a capability, requirement or scenario

#### Scenario: History switched on
- **WHEN** the user turns on history
- **THEN** results may include changes, deltas, tasks and designs
- **AND** each shows whether its change is active or archived

### Requirement: Filters by repo, capability and status
The page SHALL filter results by repo, by capability and by change status (durable, active, archived).

#### Scenario: Repo filter
- **WHEN** the user selects repo `zinet`
- **THEN** every result belongs to `zinet`

#### Scenario: Status filter with history
- **WHEN** history is on and the user selects status `active`
- **THEN** only results from changes not yet archived are shown

### Requirement: Result detail with neighbours
The page SHALL show a selected result's text, source file and linked nodes, so the user can follow from a requirement to its scenarios, tests and changes.

#### Scenario: Requirement detail
- **WHEN** the user opens a requirement
- **THEN** its scenarios, linked tests and the changes that modified it are listed
- **AND** inferred test links are marked as inferred

#### Scenario: Source path
- **WHEN** the user opens any result
- **THEN** its path inside the store is shown
