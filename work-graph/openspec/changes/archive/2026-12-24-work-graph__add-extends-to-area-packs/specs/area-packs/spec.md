## ADDED Requirements

### Requirement: A pack may extend another pack
A pack MAY declare `extends: <name or path>`, resolved like any pack (a path, or a name where the user's own pack wins). For each top-level key, the child's value SHALL replace the base's when the child sets it and SHALL be inherited when it does not. Lists SHALL NOT be merged item by item, and `area` SHALL NOT be inherited.

#### Scenario: Omitted key is inherited
- **WHEN** a pack extends `develop` and sets only `area`, `label` and `stages` with their own `classifiers`
- **THEN** the loaded pack has the child's stages and classifiers and `develop`'s `processors` and `ignore`

#### Scenario: Set key replaces, not merges
- **WHEN** the base defines three `expectations` and the child defines one
- **THEN** the loaded pack has exactly the child's one expectation

#### Scenario: Name is not inherited
- **WHEN** a child pack sets `extends: develop` and no `area`
- **THEN** the loaded pack does not take the name `develop`, and `validate_pack` reports that `area` is required

### Requirement: Extends chains are resolved and guarded
`extends` SHALL be followed through any number of bases. A cycle SHALL raise an error naming the packs in the cycle in
order; a base that cannot be found SHALL raise the unknown-area error of `Area.load` and name the pack that asked for it.

#### Scenario: Three-level chain
- **WHEN** pack `c` extends `b`, `b` extends `a`, and `a` sets `ignore` that neither `b` nor `c` sets
- **THEN** the loaded `c` has `a`'s `ignore`

#### Scenario: Cycle
- **WHEN** `a` extends `b` and `b` extends `a`
- **THEN** loading `a` raises `ValueError` whose message lists `a`, `b`, `a`

#### Scenario: Missing base
- **WHEN** a pack extends a name that matches no custom or built-in pack
- **THEN** loading raises `ValueError` naming the missing base and the pack that extends it

### Requirement: Validation checks the merged pack
The stage-reference rule of this capability SHALL apply to the merged pack, not to the child file alone.
`validate_pack` SHALL follow `extends` and return every problem of the merged pack, and SHALL also return a problem for
a cycle or a missing base instead of raising.

#### Scenario: Inherited expectation names a replaced stage
- **WHEN** a child replaces `stages` and inherits an `expectations` entry that names a stage the child no longer defines
- **THEN** `Area.load` raises `ValueError` naming the pack and the stage, and `validate_pack` lists that problem
