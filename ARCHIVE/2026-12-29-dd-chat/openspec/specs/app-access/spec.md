# app-access Specification

## Purpose

Defines who can reach the app and its stored chats, so that a personal app does not expose data or API credit to others by default.

## Requirements

### Requirement: Local by default
The system SHALL accept connections only from the machine it runs on unless network access is asked for.

#### Scenario: Default start
- **WHEN** the app is started with `dd-chat`, or from a checkout with `streamlit run src/app.py`
- **THEN** it listens on `localhost` only

### Requirement: Network access needs a password
The system SHALL refuse to serve its pages to the network when no password is set.

#### Scenario: Network option without a password
- **WHEN** `dd-chat --network` is started and `DD_CHAT_PASSWORD` is not set
- **THEN** it exits with a message that says how to set the password

#### Scenario: Network option with a password
- **WHEN** `dd-chat --network` is started and `DD_CHAT_PASSWORD` is set
- **THEN** it listens on all interfaces

#### Scenario: Address set another way
- **WHEN** the app is made to listen on a network address through Streamlit's own options and no password is set
- **THEN** every page shows only a message that a password is needed

### Requirement: Sign-in when a password is set
The system SHALL show no chat, note or setting before the correct password is entered, whenever a password is set.

#### Scenario: Wrong password
- **WHEN** a wrong password is entered
- **THEN** an error is shown and no page is available

#### Scenario: Correct password
- **WHEN** the correct password is entered
- **THEN** the app opens for that browser session

### Requirement: Private database file
The system SHALL make the chat database readable and writable only by its owner, including a database created by an earlier version.

#### Scenario: Existing database
- **WHEN** the app opens a database that other users of the machine can read
- **THEN** the file's permissions are restricted to its owner
