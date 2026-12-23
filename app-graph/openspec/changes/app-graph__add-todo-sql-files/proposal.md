## Why

Work involves things that are not text: a contract PDF, a photo of a whiteboard, a voice memo, a screen recording. Today todo-sql holds only text, so those live somewhere else with nothing connecting them to the task, note or project they belong to. **PLAN ONLY: not started; it starts after `app-graph__deploy-todo-sql-cloud`, because files need the cloud volume and a server that is always on.**

## What Changes

- **Backend:** a `files` table (owner, project or none, original name, MIME type, size, kind: document / image / audio / video, stored name, tags, `created_at`) and the bytes on the server's volume under a configurable folder. Routes: upload (multipart), list (search, kind, tag, project or personal, paging, as notes do), read the metadata, download or stream the content (with `Range` support so audio and video can seek), rename or retag, delete. Limits: a maximum size per file (default 25 MB, configurable), an allow-list of MIME types per kind, a per-user quota.
- **Attachments:** a file can be attached to a task or note (like a contact link): attach, detach, list on the task or note.
- **Visibility** follows notes: personal files are private to the owner; a project file is visible to every member and changed by its owner or a project manager.
- **Mobile:** a **Files** screen (list with a Type dropdown: All, document, image, audio, video; search; thumbnails for images), a **+** that offers Take photo, Choose photo or video, Choose file, and Record audio; a file screen that previews an image, plays audio and video, opens a document with the phone's own viewer (share sheet), renames, attaches to a task or note, and deletes after a confirmation; an Attachments section on the task and note screens.

## Capabilities

### New Capabilities
- `app-graph/todo-sql-files`: storing, limiting, serving and attaching files on the server.
- `app-graph/mobile-files`: browsing, adding, previewing and attaching files on the phone.

### Modified Capabilities
<!-- none -->

## Impact

- Backend: migration, `file_*` modules, a files folder on the volume, `python-multipart`; blueprint `backend/` gains a `files` part. The admin JSON export does **not** include file bytes; the volume backup must (see design).
- Mobile: `expo-document-picker`, `expo-image-picker`, `expo-audio` and `expo-video` (the current Expo packages for playback), `expo-file-system`, `expo-sharing`; a Files screen and an attachments block.
- Tabs: the bar has four tabs; a fifth is tight (see open questions).
