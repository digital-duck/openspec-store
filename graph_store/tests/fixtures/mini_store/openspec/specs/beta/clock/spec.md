# beta/clock Specification

## Purpose

Tells the time.

## Requirements

### Requirement: Empty input
An empty input SHALL give the epoch.

#### Scenario: Empty file
- **WHEN** the input is empty
- **THEN** the epoch is returned

#### Scenario: Empty file
- **WHEN** the input is only a comment
- **THEN** the epoch is returned
