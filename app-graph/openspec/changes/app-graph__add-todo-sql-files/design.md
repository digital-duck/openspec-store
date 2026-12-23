## Context

todo-sql keeps all data in one SQLite file on one machine's volume (option B in `docs/DEV/todo-sql-cloud-options.md`). Files are the first thing that is large and not text. Two consequences: the database must stay small (store bytes outside it), and the volume's size and backup now matter more than before.

## Decisions (proposed, for review)

- **Bytes on the volume, metadata in SQLite.** Never blobs in the database: it would bloat the file and slow every backup. File names on disk are random (not the user's name), so paths cannot collide or be guessed.
- **Streaming with `Range`** for audio and video, so playback starts at once and seeking works; documents and images are plain downloads.
- **Authorisation on every read**: the content route needs the bearer token. Expo's video and image components accept request headers, so no signed URLs are needed in the first version (a signed, short-lived URL is the fallback if a component cannot send headers).
- **Limits are server settings**: `FILES_MAX_MB` (25), `FILES_QUOTA_MB` per user (500), allow-list of types per kind. The phone shows the server's message on a refusal (413 too large, 415 type, 507 quota) and checks the size before uploading when the picker reports it.
- **Attach, do not embed**: a file belongs to a project or to a person; a task or note links to it (many to many), as contacts do. Deleting a file removes its attachments; deleting a task only detaches.
- **Backups**: the JSON export cannot carry bytes. The runbook gains "back up the files folder with the database" (volume snapshot, or a scheduled copy), and the deploy change's restore test is repeated with files.
- **Uploads from the phone** use `expo-file-system`'s upload (multipart) so a large file is not read into memory.
- **No in-app editing, no OCR, no virus scan in the first version**; the allow-list and size limit are the protection. A scan step is a later change.

## Open questions for review

1. **Tab count.** Tasks, Projects, Notes, Contacts and Files is five tabs. Options: five (crowded), or move Contacts and Files under a "More" tab, or open Files from a header button like Reminders. Which do you prefer?
2. **Limits.** 25 MB per file and 500 MB per user: right for your use? Video of any length will exceed 25 MB quickly.
3. **Which kinds first?** All four, or documents and images first (smaller, no streaming) and audio and video in a second change?
4. **Project files visibility**: all members read, owner or manager deletes: the same as notes. Agree?
5. **Disk size**: the volume plan in the deploy change is small (1 GB); files need a larger volume. What storage budget?

## Risks

- A full disk stops the whole app (SQLite included): the quota and a `/health` free-space check are the guard.
- Large uploads over a mobile network fail midway: the upload must be resumable, or fail cleanly with a retry; the first version fails cleanly.
- Content type spoofing: the server decides the kind from its own sniffing of the first bytes, not from the name the client sends.
