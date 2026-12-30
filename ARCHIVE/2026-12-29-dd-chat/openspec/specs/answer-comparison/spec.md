# answer-comparison Specification

## Purpose

Defines how best-answer picks and model comparisons relate to the answers they are about, so the leaderboard and comparisons can be trusted.

## Requirements

### Requirement: Picks on copied answers count
The system SHALL count a best-answer pick on an answer copied from an identical chatbot as a win for the answer it was copied from.

#### Scenario: Copy is picked
- **WHEN** two identical chatbots share one answer, a third gives another, and the pick is on the copy
- **THEN** the leaderboard shows one win for the shared answer's model and one contest for each of the two models

### Requirement: One best answer per question
The system SHALL keep at most one best-answer pick per question, including the answers of hidden chatbots.

#### Scenario: Hidden chatbot held the pick
- **WHEN** a hidden chatbot's answer is the pick and a visible answer to the same question is picked
- **THEN** only the visible answer is marked as best

### Requirement: Comparisons match the current answers
The system SHALL remove the comparison of a question when one of its answers is replaced.

#### Scenario: Answer redone
- **WHEN** a question has a comparison and a chatbot's answer to it is successfully redone
- **THEN** the comparison is no longer shown or saved

#### Scenario: Redo fails
- **WHEN** the redo fails
- **THEN** the old answer and its comparison are kept
