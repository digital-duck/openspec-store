## Why

Nothing tells a user that something happened: a task was assigned to them, someone commented on their note, a reminder came due. They find out only by opening the app and looking. A notification inbox, and push messages to the phone, close that gap. **PLAN ONLY: not started; it starts after `app-graph__deploy-todo-sql-cloud`, because push needs a public `https://` server.**

## What Changes

- **Backend:** a `notifications` table (recipient, kind, short text, the task, note, contact or project it is about, `created_at`, `read_at`); the server writes a notification when: a task is assigned to a user, someone else comments on a task or note the user owns or is assigned, the user is added to a project, and (from the reminders change) a reminder comes due. Routes: list (paged, unread first filter), unread count, mark one or all read, delete.
- **Devices:** a `devices` table (user, Expo push token, platform, last seen); `POST /devices` registers a token, `DELETE /devices/{token}` removes it (on Logoff). The server sends each new notification to the user's devices through the Expo push service, best effort and never blocking the request that caused it.
- **Settings:** per user, which kinds send a push (all on by default); the in-app inbox always receives them.
- **Mobile:** a **bell** in the header with an unread count, an inbox screen (tap a notification to open what it is about, swipe or tap to mark read or delete, Mark all read), a settings screen for the kinds, token registration after sign-in, and a deep link from a tapped push.

## Capabilities

### New Capabilities
- `app-graph/todo-sql-notifications`: when the server creates a notification, how it is stored, listed and sent.
- `app-graph/mobile-notifications`: the bell, the inbox, settings and push on the phone.

### Modified Capabilities
<!-- none -->

## Impact

- Backend: new migration, `notification_*` and `device_*` modules, hooks in the task assign, comment and project member paths; blueprint `backend/` gains a `notifications` part.
- Mobile: header bell, inbox and settings screens, `expo-notifications`, a development build (see design).
- Needs the cloud deploy first; an Expo project id and Android push credentials (FCM) for the release build.
