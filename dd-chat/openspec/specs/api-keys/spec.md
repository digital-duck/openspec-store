# api-keys Specification

## Purpose

Defines how long an API key typed in the app is used, and how the user removes it, without ever writing the key to disk.

## Requirements

### Requirement: Typed key stays in use
The system SHALL use a typed API key until it is replaced, forgotten by the user, or the app stops.

#### Scenario: Returning to Settings
- **WHEN** a key is typed, another page is opened, and Settings is opened again
- **THEN** the key is still in use

#### Scenario: Second browser session
- **WHEN** a key is typed and Settings is opened in a second browser session
- **THEN** the key is still in use

### Requirement: Typed key can be forgotten
The system SHALL let the user forget a typed key, after which the key from the environment or the `.env` file applies again.

#### Scenario: Forget button
- **WHEN** a typed key is in use and the user presses its Forget button
- **THEN** the typed key is no longer used
