# Tasks

Moved from `add-hosted-console`, whose code, server files and runbook are done. Tasks marked **(owner)** need your accounts, devices or money. Follow `docs/private-cloud/hosted-server.md` in the `zinets` repo.

## 0. Before the server is set up

- [ ] 0.1 **(owner)** Publish `openspec-store` 0.2.0 and the Console release that needs it; verify `pip index versions openspec-store` lists 0.2.0. Step 6 of the runbook uses `openspec-store connect`, which 0.1.0 does not have

## 1. Cutover

- [ ] 1.1 **(owner)** Install the private-network client at both locations, before anything else; verify the two devices see each other
- [ ] 1.2 **(owner)** Save what you want to keep from the mini-PC, install Ubuntu Server LTS on it and follow the setup part with an empty database; verify a short chat turn on one repo runs and its commit can be pushed
- [ ] 1.3 **(owner)** Check access: the pages load and stay connected from both locations, a turn started at one is answered at the other, ports 22, 8001 and 8501 do not answer on the mini-PC's home-network address, and 8001 does not answer on the private one
- [ ] 1.4 **(owner)** Unplug the mini-PC and plug it in again; verify it powers on and the pages come back without signing in to it
- [ ] 1.5 **(owner)** Push all work from the desktop, stop its Console and move the database and settings; verify the Chat Log lists the old conversations and a message in one of them is answered with the notice
- [ ] 1.6 **(owner)** Set up the daily download on your computer, at the other location if possible, and run it once; verify the newest backup arrives and opens after a restore to a temporary folder
