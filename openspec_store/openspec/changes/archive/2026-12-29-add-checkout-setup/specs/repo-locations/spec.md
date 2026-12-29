# Spec Delta

## MODIFIED Requirements

### Requirement: Registered repos can gain a location
Registering a repo that already points at its store SHALL record its location in the checkout that holds the store, and change nothing else. Naming another checkout SHALL be refused.

#### Scenario: Already registered
- **WHEN** an already registered repo with nothing to migrate is registered again
- **THEN** its location is recorded and the command succeeds

#### Scenario: Held by a checkout that is not the default
- **WHEN** the repo's store is in checkout B, the default is checkout A, and no checkout is named
- **THEN** the location is recorded in checkout B

#### Scenario: Another checkout named
- **WHEN** the repo's store is in checkout B and checkout A is named
- **THEN** the command fails, names checkout B, and records nothing
