## ADDED Requirements

### Requirement: Reminders
The server SHALL let a user create, list, change, snooze, finish and delete reminders that are private to them, each with a text, a time, an optional time zone and repeat, and optionally about a task, note or contact the user can see.

#### Scenario: Create
- **WHEN** a user creates a reminder with a time and a text
- **THEN** it is stored as pending and listed among their upcoming reminders

#### Scenario: Private
- **WHEN** another user lists reminders
- **THEN** they do not see it, even for a shared task

### Requirement: Firing
The server SHALL, within one minute of a pending reminder's time, create a notification for its owner and then either mark it done or move it to its next repeat.

#### Scenario: One-time
- **WHEN** a one-time reminder is due
- **THEN** a notification is created once and the reminder is marked done

#### Scenario: Daily at local time
- **GIVEN** a daily reminder at 09:00 in a time zone
- **WHEN** daylight saving time changes
- **THEN** the next reminder is still at 09:00 local time

#### Scenario: Server was down
- **WHEN** the server starts and finds a reminder several repeats overdue
- **THEN** it fires once and schedules the next future time
