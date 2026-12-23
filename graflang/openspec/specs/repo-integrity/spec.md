# graflang/repo-integrity Specification

## Purpose

Keeps the graflang test suite trustworthy and the repository limited to sources.

## Requirements

### Requirement: Offline suite passes deterministically
The offline `pytest` run SHALL pass in the `graf` environment, and no test SHALL depend on run-to-run noise in model or embedding output.

#### Scenario: Repeated runs agree
- **WHEN** the v2 recipe comparison tests run three times in a row
- **THEN** every run passes

### Requirement: Run output is not tracked
Run artifacts (SQLite caches, run output folders, status files written by recipes) SHALL be ignored by git and not tracked.

#### Scenario: Clean tree after tests
- **WHEN** the full suite finishes
- **THEN** `git status` shows no changes

### Requirement: One Cedar engine
Cedar policy checks SHALL go through the official engine (`cedarpy`) only; the repository SHALL NOT carry a second hand-written Cedar compiler.

#### Scenario: No legacy compiler
- **WHEN** the source tree is searched for `grafc.cedar`
- **THEN** nothing is found

### Requirement: Offline suite makes no live network calls
Tests in the default mode SHALL NOT call a live web search or model API, and SHALL NOT wait on a recipe's real sleep or terminal input.

#### Scenario: Recipes with web search
- **WHEN** the v2 recipe comparison runs a recipe that uses `web_search`
- **THEN** the tool gets canned results from the test stub, and the recipe finishes in seconds
