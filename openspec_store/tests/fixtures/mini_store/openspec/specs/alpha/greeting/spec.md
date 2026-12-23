# alpha/greeting Specification

## Purpose

Says hello to people by name.

## Requirements

### Requirement: Greeting uses the name
The greeter SHALL include the name it was given.

#### Scenario: Name given
- **WHEN** the name is "Ada"
- **THEN** the greeting is "Hello, Ada"

#### Scenario: Blank name
- **WHEN** the name is blank
- **THEN** the greeting is "Hello, friend"

### Requirement: Greeting can be loud
The greeter SHALL shout when asked.

#### Scenario: Loud greeting
- **WHEN** loud is on
- **THEN** the greeting is upper case

### Requirement: Short names
Short or generic scenario names SHALL NOT be claimed by title.

#### Scenario: Shout
- **WHEN** a person shouts
- **THEN** nothing is claimed

#### Scenario: Generic thing
- **WHEN** a thing is generic
- **THEN** it fits too many tests

### Requirement: Unfinished work
Something nobody wrote scenarios for yet.
