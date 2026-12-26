# chat-sessions Specification

## Purpose

Defines what the app keeps of a chat and when, so that no answer the user received or paid for is lost by using the page normally.

## Requirements

### Requirement: Hidden chatbots keep their answers
The system SHALL keep a chatbot's saved messages when the chatbot is hidden by lowering the number of chatbots or by loading a preset with fewer.

#### Scenario: Number of chatbots lowered
- **WHEN** a chat with answers from three chatbots is open and the number of chatbots is set to two
- **THEN** two columns are shown and the saved session still holds the answers of all three

#### Scenario: Smaller preset loaded
- **WHEN** a preset with fewer chatbots than the open chat is loaded
- **THEN** the saved session still holds every chatbot's answers

#### Scenario: Browser page reloaded
- **WHEN** the number of chatbots was lowered and the page is opened in a new browser session
- **THEN** the chosen number of columns is shown and the hidden answers are still saved

#### Scenario: Session opened from Review
- **WHEN** a session with a hidden chatbot is opened from the Review page
- **THEN** every chatbot of the session is shown, up to the maximum number of columns

### Requirement: Export contains the visible chatbots
The system SHALL export from the Chats page only the chatbots that are shown.

#### Scenario: Export with a hidden chatbot
- **WHEN** a chat is exported while one of its chatbots is hidden
- **THEN** the file holds only the visible chatbots' answers

### Requirement: Received answers survive an interruption
The system SHALL keep every answer that has arrived when a round of questions is interrupted.

#### Scenario: Interrupted round
- **WHEN** one chatbot has answered, another has not, and the page is rerun by a click
- **THEN** the received answer is in the chat and is saved
- **AND** the chatbot without an answer shows an error with a Retry button
