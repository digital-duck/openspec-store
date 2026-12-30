## ADDED Requirements

### Requirement: Reminder list and add
The app SHALL list the user's reminders, upcoming first, and let them add one with a text, a date and time and a repeat, from a + control, optionally about the task, note or contact they are viewing.

#### Scenario: Add from a task
- **WHEN** a user taps + in a task's Reminders section and picks a date and time
- **THEN** the reminder is listed on that task and in the Reminders list

### Requirement: Snooze and finish
The app SHALL let the user snooze or finish a reminder from the list and from its notification.

#### Scenario: Snooze
- **WHEN** a user taps Snooze on a due reminder
- **THEN** it is due again after the chosen time
