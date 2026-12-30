## Context

todo-sql keeps all data in one SQLite file on one machine's volume (option B in `docs/DEV/todo-sql-cloud-options.md`). Files are the first thing that is large and not text. Two consequences: the database must stay small (store bytes outside it), and the volume's size and backup now matter more than before.

## Decisions (proposed, for review)

- **Bytes on the volume, metadata in SQLite.** Never blobs in the database: it would bloat the file and slow every backup. File names on disk are random (not the user's name), so paths cannot collide or be guessed.
- **Documents and images first**: both are plain downloads. Audio and video, with `Range` streaming, recording and playback, are a later change.
- **Files opens from a header button**, like Reminders, so the tab bar stays at four.
- **Authorisation on every read**: the content route needs the bearer token. Expo's image component accepts request headers, and a document is downloaded with the token to a local file before the share sheet opens it, so no signed URLs are needed in the first version.
- **Limits are server settings**: `FILES_MAX_MB` (100), `FILES_QUOTA_MB` per user (2048), allow-list of types per kind. The phone shows the server's message on a refusal (413 too large, 415 type, 507 quota) and checks the size before uploading when the picker reports it.
- **Attach, do not embed**: a file belongs to a project or to a person; a task or note links to it (many to many), as contacts do. Deleting a file removes its attachments; deleting a task only detaches.
- **Backups**: the JSON export cannot carry bytes. The runbook gains "back up the files folder with the database" (volume snapshot, or a scheduled copy), and the deploy change's restore test is repeated with files.
- **Uploads from the phone** use `expo-file-system`'s upload (multipart) so a large file is not read into memory.
- **No in-app editing, no OCR, no virus scan in the first version**; the allow-list and size limit are the protection. A scan step is a later change.

## Open questions for review

1. **Project files visibility**: all members read, owner or manager changes and deletes: the same as notes. Agree?
2. **Disk size**: the volume plan in the deploy change is 1 GB, less than one user's 2 GB quota. What storage budget?
3. **Attaching a personal file to a project task or note**: members could see the attachment but not open it. Refuse it, or something else?

## Risks

- A full disk stops the whole app (SQLite included): the quota and a `/health` free-space check are the guard.
- Large uploads (up to 100 MB) over a mobile network fail midway: the upload must be resumable, or fail cleanly with a retry; the first version fails cleanly. The server writes an upload to disk as it arrives rather than holding it in memory.
- Content type spoofing: the server decides the kind from its own sniffing of the first bytes, not from the name the client sends.
