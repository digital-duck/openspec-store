# Spec Delta

## ADDED Requirements

### Requirement: Dated snapshots can be kept
With `--snapshot <name>`, the command SHALL update the current roadmap and SHALL also write the same content to `openspec/roadmaps/<today>-<name>.graph.yaml` in the same OpenSpec root.

#### Scenario: Snapshot at a milestone
- **WHEN** `--snapshot mvp-1` is given
- **THEN** the current roadmap and a dated copy named `mvp-1` are written

#### Scenario: Later runs
- **WHEN** the roadmap is regenerated after a snapshot
- **THEN** the snapshot is unchanged

#### Scenario: Snapshots are not changes
- **WHEN** a root holds snapshots
- **THEN** they do not appear as changes or specs in OpenSpec or in the roadmap

### Requirement: Snapshots are not overwritten
The command SHALL exit non-zero and write nothing when the snapshot file already exists, when the name is not kebab-case, or when `--snapshot` is combined with `--print-path`.

#### Scenario: Same name on the same day
- **WHEN** `--snapshot mvp-1` is run twice on one day
- **THEN** the second run fails and both files are as the first run left them
