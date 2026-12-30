## ADDED Requirements

### Requirement: Notifications are created for events that concern a user
The server SHALL create a notification for a user when a task is assigned to them, when someone else comments on a task or note they own or are assigned, when they are added to a project, and when a reminder of theirs comes due, and SHALL NOT notify the person who caused the event.

#### Scenario: Assigned
- **WHEN** a manager assigns a task to a member
- **THEN** the member has an unread notification naming the task

#### Scenario: Own action
- **WHEN** a user comments on their own task
- **THEN** no notification is created for them

### Requirement: Listing and reading
The server SHALL list a user's own notifications newest first, count the unread ones, and let the user mark one or all as read or delete one.

#### Scenario: Unread count
- **WHEN** a user has three unread notifications and marks one read
- **THEN** the unread count is two

### Requirement: Push to devices
The server SHALL send each new notification to the user's registered devices when the user's settings allow its kind, without failing or delaying the request that caused it, and SHALL remove a device the push service reports as unregistered.

#### Scenario: Push fails
- **WHEN** the push service cannot be reached
- **THEN** the notification is still stored and the original request succeeds
