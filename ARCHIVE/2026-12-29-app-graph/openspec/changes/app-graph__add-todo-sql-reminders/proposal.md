## Why

A task has a due date but nothing prompts the user when it matters: the date passes silently. A reminder says "tell me at this time" about a task, a note or a contact, once or on a schedule. **PLAN ONLY: not started; it starts after the notifications change, which delivers it.**

## What Changes

- **Backend:** a `reminders` table (owner, the thing it is about: one of task, note, contact or none, text, `remind_at` in UTC, the user's time zone name, repeat none / daily / weekly / monthly, status pending / done, `last_fired_at`). Routes: list the user's reminders (upcoming first, filter by status or by target), create, update, delete, mark done; snooze (move `remind_at` forward).
- **Scheduler:** a loop inside the server process checks every 30 seconds for pending reminders that are due, creates a notification for each (see the notifications change), and either marks it done or moves `remind_at` to the next repeat. One machine, one writer, so no locking is needed.
- **Mobile:** a **Reminders** list (reached from the header, not a fifth tab), a **+** to add one, a bell-style "due" indicator, a reminder section on the task, note and contact screens, a date and time picker, and Snooze / Done on a notification about a reminder.

## Capabilities

### New Capabilities
- `app-graph/todo-sql-reminders`: what a reminder is, when it fires, how it repeats.
- `app-graph/mobile-reminders`: adding, listing, snoozing and finishing reminders on the phone.

### Modified Capabilities
<!-- none -->

## Impact

- Backend: migration, `reminder_*` modules, a scheduler started with the app; blueprint `backend/` gains a `reminders` part.
- Mobile: a reminders block and screens; the date and time picker already in use for dates gains a time.
- Depends on `app-graph__add-todo-sql-notifications` (delivery) and the cloud deploy (a server that is always on).
