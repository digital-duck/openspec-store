## MODIFIED Requirements

### Requirement: Engine lists selectable repos
The engine SHALL list the registered OpenSpec stores, each with its code folder when known, and SHALL refuse any repo that is not one of them.

#### Scenario: List repos
- **WHEN** a client asks for the repo list
- **THEN** it receives the registered stores

#### Scenario: Unknown location
- **WHEN** a store has no recorded code folder
- **THEN** it is listed without one

#### Scenario: A path or unknown name
- **WHEN** a client names a repo that is not a registered store
- **THEN** the request is refused and nothing is read or written
