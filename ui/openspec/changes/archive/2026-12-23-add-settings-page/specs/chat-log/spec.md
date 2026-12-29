## ADDED Requirements

### Requirement: The model of a turn is shown
The system SHALL record, for each turn, the model the agent reported using, and the Chat Log SHALL show it. A turn with none recorded SHALL say nothing about the model.

#### Scenario: Model changed between turns
- **WHEN** two turns of a conversation used different models
- **THEN** each turn shows its own

#### Scenario: Older turn
- **WHEN** a turn was recorded before models were
- **THEN** no model is shown or guessed
