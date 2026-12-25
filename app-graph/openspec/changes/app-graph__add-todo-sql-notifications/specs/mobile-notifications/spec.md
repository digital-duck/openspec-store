## ADDED Requirements

### Requirement: Bell and inbox
The app SHALL show a bell in the header with the unread count, and an inbox listing notifications newest first that open what they are about when tapped.

#### Scenario: Open a notification
- **WHEN** a user taps a notification about a task
- **THEN** that task opens and the notification is marked read

### Requirement: Push
The app SHALL register the phone for push after sign-in, remove the registration on Logoff, and open the right screen when a push is tapped.

#### Scenario: Logoff
- **WHEN** a user logs off
- **THEN** the phone no longer receives their pushes

### Requirement: Settings
The app SHALL let the user choose which kinds of notification send a push.

#### Scenario: Turn a kind off
- **WHEN** a user turns off a kind
- **THEN** it still appears in the inbox but is no longer pushed
