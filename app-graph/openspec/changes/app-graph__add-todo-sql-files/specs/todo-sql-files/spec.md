## ADDED Requirements

### Requirement: Upload and limits
The server SHALL accept an uploaded file from a signed-in user, personal or into a project where they may write, and SHALL refuse a file that is too large, of a type not allowed, or that would exceed the user's quota, with a clear message.

#### Scenario: Upload an image
- **WHEN** a user uploads a permitted image within the limits
- **THEN** it is stored and listed with its name, size and kind image

#### Scenario: Too large
- **WHEN** a file exceeds the size limit
- **THEN** the server answers 413 and stores nothing

#### Scenario: Not allowed
- **WHEN** the file's content is of a type not on the allow-list
- **THEN** the server answers 415, whatever name or type the client claimed

### Requirement: Serving
The server SHALL serve a file's content only to a user who may see it, and SHALL support byte ranges so audio and video can be played and sought.

#### Scenario: Range request
- **WHEN** a signed-in member requests part of a video with a Range header
- **THEN** the server answers 206 with that part

#### Scenario: Not visible
- **WHEN** a user requests a personal file of someone else
- **THEN** the server answers 404

### Requirement: Attachments
The server SHALL let a user who may write attach a file to a task or note they can see and detach it, and SHALL remove a file's attachments when the file is deleted.

#### Scenario: Attach
- **WHEN** a writer attaches a project file to a project task
- **THEN** the file is listed on the task
