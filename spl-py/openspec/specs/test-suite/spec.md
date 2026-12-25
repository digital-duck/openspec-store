# spl-py/test-suite Specification

## Purpose

Defines what a healthy, portable test run means for this repository: external-tool tests skip rather than fail when their dependency is absent, tests do not depend on machine-local state, and the default suite is green on main.

## Requirements

### Requirement: Environment-dependent tests skip when their tool is absent
Tests that require an external tool or service (Sage, Lean/Mathlib, Ollama, a live LLM) SHALL skip with an explicit reason when that dependency is unavailable, rather than fail.

#### Scenario: Mathlib is not available
- **WHEN** the test suite runs on a machine where Lean Mathlib elaboration is unavailable
- **THEN** the Mathlib-tier tests are reported as skipped with a reason, not failed

#### Scenario: Dependency is available
- **WHEN** the required tool is present
- **THEN** the tests run and assert normally

### Requirement: Tests do not depend on machine-local state
Tests SHALL create any registry, library, or fixture state they need, and SHALL NOT rely on state left by prior manual commands (for example a promoted TOOL_API library).

#### Scenario: Clean checkout
- **WHEN** the suite runs on a fresh checkout with the `spl123` environment installed
- **THEN** no test fails because of missing locally promoted tools or other manual setup

### Requirement: The default suite is green on main
Running `pytest` with the `spl123` environment SHALL report no failures on the main branch. Tests that cannot pass in a given environment SHALL skip.

#### Scenario: Full run
- **WHEN** `pytest` is run on main
- **THEN** the result contains zero failed tests
