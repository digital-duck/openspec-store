## Context

todo-sql runs as one process with one SQLite file (see `docs/DEV/todo-sql-cloud-options.md`, option B). That makes an in-process hook after a commit enough: no queue, no second service. Activity history already records the same events through SQL triggers.

## Decisions (proposed, for review)

- **In-app inbox first, push second.** The inbox is the source of truth; a failed push never loses a notification.
- **Write notifications from the application layer, not SQL triggers.** Triggers already feed activity history, but a notification needs the recipient list and the user's settings; that logic reads more clearly in Python and is easier to test.
- **Expo push service** (`https://exp.host/--/api/v2/push/send`) rather than calling FCM directly: one HTTP call, tokens are Expo tokens, no Google SDK on the server. The server records the receipt errors (`DeviceNotRegistered`) and deletes dead tokens.
- **Never notify the person who did the thing** (no push for your own comment).
- **Deep link:** the push data carries `{route}` such as `project/4/task/10` or `note/7`, opened with the router on tap.
- **Retention:** keep 90 days, then delete read notifications; the admin export does not include notifications.

## Open questions for review

1. **Expo Go and push.** Since Expo SDK 53, remote push on Android no longer works inside Expo Go; it needs a **development build** (EAS) or a release build. Please confirm this at planning time (the platform changes often). If true, this change also needs the EAS build set-up, which the cloud change already lists as the release build over `https://`.
2. **Which events** beyond the four listed (for example "due tomorrow", "added as a milestone owner")?
3. **Quiet hours**: a per-user window with no push? Proposed: not in the first version.
4. **Email** as a second channel: out of scope here.

## Risks

- Push delivery is best effort and depends on Google and Expo; the inbox covers that.
- Two writers cannot happen (one machine), but a hook that fails must not roll back the user's action: wrap it and log.
