## Context

A phone cannot be asked "is this due?" while the app is closed, so the server decides and tells the phone (through the notifications change). The server is one process (option B), so a loop in that process is the scheduler.

## Decisions (proposed, for review)

- **Server-side scheduling, push delivery.** The phone does not schedule local alarms in the first version (they would not work across devices and are lost on reinstall). A local-notification fallback for offline use belongs to the offline change.
- **Time is stored in UTC with the user's IANA time zone name**, so "every day at 09:00" stays at 09:00 local time across daylight saving changes; the repeat is computed in the zone, then converted.
- **Repeats are simple**: none, daily, weekly, monthly (same day of month, clamped to the month's end). No custom rules in the first version.
- **A missed reminder fires once on start-up**, not once per missed repeat (the server may have been down).
- **A reminder about a thing is deleted with the thing** (task, note or contact delete cascades); a reminder with no target is allowed.
- **Visibility**: a reminder is private to its owner, even when its target is in a shared project; a user can only target things they can see.

## Open questions for review

1. **Scheduler in the app process vs a separate worker.** In-process is simplest and fits option B; if the app ever runs on more than one machine, move it out. Is that acceptable?
2. **Snooze choices** on the notification: 10 minutes, 1 hour, tomorrow? Proposed those three.
3. **Reminders for personal tasks only, or project tasks too?** Proposed: both, private to the owner.
4. **Default time** when a task has only a due date: 09:00 local on that date?

## Risks

- A loop that dies silently: log each cycle's count and expose the last run time on `/health`.
- Daylight saving edge cases (a time that does not exist or repeats): tested with fixed cases.
