# Spec Delta

## ADDED Requirements

### Requirement: Other graph formats are not indexed as GraphLang
The build SHALL NOT index a `*.graph.yaml` file that is a zinet graph (top-level `primitives`, `concepts` or `applications` and no `workflow`) as a GraphLang recipe or part.

#### Scenario: Roadmap file in a project
- **WHEN** a project contains `openspec/roadmap.graph.yaml`
- **THEN** the build creates no recipe or part node for it

#### Scenario: GraphLang workflow
- **WHEN** a `*.graph.yaml` file has a `workflow` mapping
- **THEN** it is indexed as before
