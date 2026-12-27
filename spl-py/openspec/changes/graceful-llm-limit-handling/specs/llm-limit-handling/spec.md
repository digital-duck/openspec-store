# Spec Delta

## Purpose

Defines how LLM usage limits, rate limits and provider unavailability are detected, surfaced as typed errors to workflows, and reported to CLI users without tracebacks.

## ADDED Requirements

### Requirement: Limit detection is configurable data
The classifier SHALL decide whether a failed LLM call hit a usage or rate limit from weighted signal families defined in a YAML file, not from hardcoded keywords. A call is a limit when the summed weight of hit signals divided by total weight meets the configured threshold.

#### Scenario: Unseen window length
- **WHEN** a failure says "You've hit your 4-hour limit, resets 9pm"
- **THEN** it is classified as a limit without any code change

#### Scenario: Non-English message
- **WHEN** a failure message matches limit, exhaustion and reset signals in another language configured in the YAML
- **THEN** it is classified as a limit

#### Scenario: Below threshold
- **WHEN** a failure message hits too few signals to reach the threshold
- **THEN** it is not classified as a limit

### Requirement: Classifier configuration is layered and safe
Configuration SHALL be merged in order: packaged default, user file, file named by an environment variable, per-provider overrides, with later layers winning. An invalid or unreadable layer MUST NOT crash a call.

#### Scenario: Per-provider threshold
- **WHEN** a provider override sets its own threshold
- **THEN** that threshold applies only to that provider

#### Scenario: Bad regex
- **WHEN** a configured pattern fails to compile
- **THEN** the layer is skipped with a warning naming the file and key, and the remaining layers still apply

### Requirement: Text signals apply only to failures
Text-based signals SHALL be evaluated only on failed calls, never on successful generated content.

#### Scenario: Prose about limits
- **WHEN** a successful generation contains the words "usage limit"
- **THEN** it is not treated as a limit

### Requirement: Limits surface as typed workflow errors
A call classified as a limit SHALL raise `ModelOverloaded`; an unreachable provider SHALL raise `ModelUnavailable`. The exception SHALL keep the provider message and carry the match score and, when parseable, a retry-after hint.

#### Scenario: Workflow handles a limit
- **WHEN** a limit occurs inside a workflow with `EXCEPTION WHEN ModelOverloaded`
- **THEN** that handler runs

#### Scenario: Reset time parsed
- **WHEN** the message contains "resets 8:50am (America/New_York)"
- **THEN** the exception exposes the reset time

### Requirement: CLI reports limits without a traceback
When a run fails with `ModelOverloaded` or `ModelUnavailable`, `spl3 run` SHALL print one human-readable line (including the reset time if known) and exit with status 75. The traceback SHALL be printed only with `--verbose`.

#### Scenario: Default output
- **WHEN** `spl3 run` hits a usage limit
- **THEN** stderr shows a single-line message, no traceback, and the exit status is 75

#### Scenario: Verbose output
- **WHEN** the same failure occurs with `--verbose`
- **THEN** the traceback is also printed

#### Scenario: Other errors unchanged
- **WHEN** a run fails for any other reason
- **THEN** behaviour and exit status are unchanged

### Requirement: Classification is explainable
The classifier SHALL expose, for any message, the per-signal hits, score and verdict so users can tune the YAML.

#### Scenario: Explain a message
- **WHEN** a message is checked with the explain tool
- **THEN** it lists each signal as hit or missed, the score, and the threshold
