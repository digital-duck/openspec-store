## ADDED Requirements

### Requirement: The Specs view looks like the Changes view
The Specs view SHALL show the selected spec's name in a light-blue box, in the colour used for the roadmap path, with the spec's state, its changes and the changes modifying it to the right of the box and outside it.

#### Scenario: A spec is selected
- **WHEN** the user picks a spec in the Specs view
- **THEN** its name is in the box and its state and related changes are beside it, not inside it

### Requirement: Specs are listed by state
The Specs view SHALL list draft specs first, then published specs that are being modified, then published specs, each group in natural name order. Each entry SHALL keep its state mark.

#### Scenario: Mixed states
- **WHEN** a repo has draft, being-modified and published specs
- **THEN** the list shows the drafts first, then those being modified, then the published ones

#### Scenario: The first entry
- **WHEN** the address names no spec
- **THEN** the first spec of the list, a draft if there is one, is selected and shown
