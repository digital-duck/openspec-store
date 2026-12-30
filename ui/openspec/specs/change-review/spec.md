# change-review Specification

## Purpose

Lets the developer see, before a change is merged, released or archived, what was reviewed, what is still open and what was decided about it.

## Requirements

### Requirement: A change can carry a review
A change of the schema SHALL be able to hold a `review.md`, written when the developer asks for a review, such as of a pull request or before going to production. Merging, releasing and archiving SHALL NOT require it.

#### Scenario: Asked for
- **WHEN** the developer asks for a review of a change
- **THEN** the agent writes `review.md` in the change's folder

#### Scenario: Not asked for
- **WHEN** a change is archived without a review
- **THEN** it is archived

### Requirement: A review states what is open
The review SHALL name the commits or pull request it looked at, and list its findings, every unticked task, every unticked or missing check of `verify.md`, and what it did not look at. It SHALL NOT tick a task or check, and SHALL leave the decision to the developer.

#### Scenario: Reviewer named
- **WHEN** a review is written
- **THEN** it names the agent and model that wrote it, and a person only if one was named to it

#### Scenario: Code changed afterwards
- **WHEN** commits follow the ones a review names and the agent is asked whether the change is ready
- **THEN** it says the review is out of date

#### Scenario: Open security change
- **WHEN** a reviewed change links a security change that is not archived
- **THEN** the review names it as open

#### Scenario: Unticked task
- **WHEN** a reviewed change has an unticked task
- **THEN** the review names it as open

#### Scenario: Unsigned verify document
- **WHEN** the change has a `verify.md` with no result or sign-off
- **THEN** the review says that the checks are not signed off

#### Scenario: The developer's decision
- **WHEN** the developer has not said what to do about the open items
- **THEN** the decision in the review is empty
