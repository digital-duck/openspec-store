# hosted-console Specification

## Purpose

Lets one user run the Console on a server and use it from several places, with one history, without exposing it to the internet.

## Requirements

### Requirement: The hosted Console is reached only through a private network
The documented server setup SHALL make the pages reachable over HTTPS from the user's own devices on a private network, and SHALL NOT open a port of the Console to the internet. The engine and the pages SHALL listen on loopback only.

#### Scenario: From the user's device
- **WHEN** a device on the user's private network opens the server's private address
- **THEN** the pages load, stay connected and show the same repos and conversations as from any other of the user's devices

#### Scenario: From the internet
- **WHEN** a device outside the private network tries the server's public address on the ports of the engine and the pages
- **THEN** no connection is made

#### Scenario: Engine from another device
- **WHEN** a device on the private network tries the engine's port
- **THEN** no connection is made; only the pages are published

### Requirement: The hosted Console runs without an open terminal
The setup SHALL start the engine and the pages when the server boots and again after a crash, under an account that is not root and has no administrator rights. A schema that is not current SHALL stop the start, as it does elsewhere, with the reason in the service's log.

#### Scenario: Reboot
- **WHEN** the server restarts
- **THEN** the pages are reachable again without anyone signing in to the server

#### Scenario: Crash
- **WHEN** the engine process ends unexpectedly
- **THEN** it is started again

#### Scenario: Schema not current
- **WHEN** the package was upgraded and `openspec-console migrate` was not run
- **THEN** the engine does not run, and its log names the command to run

### Requirement: Work goes on when the user leaves
A running turn on the hosted Console SHALL go on when the user closes the page, and SHALL be there, with any request that waits, when the user opens the Console from another device.

#### Scenario: Change of location
- **WHEN** the user starts a turn at one location, closes the browser and opens the Console at the other
- **THEN** the conversation shows what happened since, and a waiting permission request can be answered there

### Requirement: The history is backed up while in use
A backup command SHALL write a complete, consistent copy of the SQLite database while the Console is running, readable by the server account only. It SHALL keep a set number of copies and remove older ones of its own. It SHALL run every night on the server.

#### Scenario: Backup during a write
- **WHEN** the backup runs while a turn is being recorded
- **THEN** the copy opens as a valid database, holds everything committed before the backup began, and the turn is recorded without an error

#### Scenario: Old copies
- **WHEN** more copies exist than are to be kept
- **THEN** the oldest are removed, and files the backup did not make are left alone

#### Scenario: Failure
- **WHEN** the database is missing, or the copy cannot be written
- **THEN** the command ends with an error that says why, no partial copy is left under a backup's name, and no older copy is removed

### Requirement: Backups are downloaded to the user's computer
A download command on the user's computer SHALL copy the server's backups that it does not have yet over the private network, check the newest one and keep a set number. The server SHALL NOT hold a credential for the place the downloads go. The documented setup SHALL run it daily, and at the next start when the computer was off.

#### Scenario: Computer was off
- **WHEN** the computer was off for several nights and is started
- **THEN** the backups made in the meantime that are still on the server are downloaded

#### Scenario: Gone on the server
- **WHEN** the server's backup folder is empty or a backup was removed there
- **THEN** the copies already downloaded are kept

#### Scenario: Trouble is visible
- **WHEN** the server cannot be reached, the newest copy is damaged, or it is more than 2 days old
- **THEN** the command ends with an error that says which, and removes nothing

### Requirement: A backup or another machine's history can be put in place
The setup SHALL document how to start a server from a copy of a database made by the backup command, whether it comes from that server or from the user's own computer, and the Console SHALL show the conversations in it.

#### Scenario: Move from the user's computer
- **WHEN** the database and settings file of the user's computer are put in place on the server, and `openspec-console migrate` is run
- **THEN** the Chat Log lists the conversations recorded before the move, and the Settings page shows the user's choices
