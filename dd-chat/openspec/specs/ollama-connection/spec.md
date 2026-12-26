# ollama-connection Specification

## Purpose

Defines how the app finds the local Ollama server, so that a setting that works for Ollama itself also works here.

## Requirements

### Requirement: Ollama host formats
The system SHALL accept `OLLAMA_HOST` with or without a scheme and port, for both listing models and asking them.

#### Scenario: Host and port without a scheme
- **WHEN** `OLLAMA_HOST` is `127.0.0.1:11434`
- **THEN** the app connects to `http://127.0.0.1:11434`

#### Scenario: Listen-on-all address
- **WHEN** `OLLAMA_HOST` is `0.0.0.0`
- **THEN** the app connects to `http://127.0.0.1:11434`

#### Scenario: Full address
- **WHEN** `OLLAMA_HOST` is `https://ollama.example.org`
- **THEN** the app uses that address unchanged

### Requirement: Unusable Ollama address
The system SHALL treat an address it cannot use as Ollama not running, and SHALL NOT fail to show the page.

#### Scenario: Malformed address
- **WHEN** `OLLAMA_HOST` is not a valid address
- **THEN** the pages open and Ollama offers no models
