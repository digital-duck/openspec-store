# Proposal

## Why

`add-hosted-console` was archived with its code, server files and runbook done, and the steps on real hardware not yet tried. The owner plans to set up the mini-PC around 2027-01-06. This change keeps those steps open until they are verified.

## What Changes

- Verify the setup on the owner's mini-PC and devices: install, access from both locations, power-cycle, moving the history, and the daily backup download.
- Correct the runbook or the server files where a step does not work as written.

**Points where the developer must answer:** none added, changed or removed.

**Out of scope:** new behaviour. The requirements are in the `hosted-console` and `agent-runner` specs.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None.

## Impact

`docs/private-cloud/hosted-server.md` in the `zinets` repo and `deploy/server/`, only where verification finds a fault.
