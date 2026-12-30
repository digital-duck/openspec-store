# Verify: add-mobile-access

## What this covers

> 4.1 Add "From a phone" to `docs/DEV/console-design.md` section 14 and a line to `README.md` ... verify the steps match what task 4.2 did

> 4.2 **(owner)** Open the Console from your phone over the private network: see the waiting notice, answer a permission request and a question, read a change's documents, approve one, lock the phone and reload; verify each works and note what does not

A person is needed because it takes your phone, your private-network account and your judgement of whether it is usable. The documentation of 4.1 is written; only its match with what you do here is open.

Already covered: `pytest` checks what the pages draw. A trial in headless Chrome at 390 px, with a scripted agent, checked picking a change, reloading, answering a permission request, the notice clearing, scrolling of a wide table and code block, and the wide layout returning. It did not cover a real phone or its browser, touch comfort, the on-screen keyboard, a question form, Approve from the phone, locking the phone, or the Specs and Decisions views by eye.

## Before you start

About 30 minutes, including the Tailscale setup. Tailscale's free personal plan is enough. The agent turns cost what any turn costs. Approve writes an entry to `openspec/decisions.yaml` of the store.

Your desktop will publish its pages to every device on your private network, and whoever opens them can run commands there. Restart `openspec-console serve` and `openspec-console ui` with the new code first (section A).

Tailscale puts your own devices on a private network, called a *tailnet*. Devices signed in to the same account can reach each other from anywhere, and nobody else can. You need no router changes and no public address.

## Setup

### A. Restart the Console on the desktop

Do this when no turn is running, including a Console chat: the restart stops it.

1. In the terminals running `openspec-console serve` and `openspec-console ui` (port 8501), press Ctrl+C.
2. Start both again the same way, from the same folders and with the same environment variables.
3. Open <http://localhost:8501> on the desktop and check that the Console loads.

On 2026-12-28 a second pair was also running (pages on 8502, engine on 8002). These steps publish 8501 only.

### B. Install Tailscale on the Ubuntu desktop (22.04)

1. Install it. This runs Tailscale's install script as root; to read it first, open <https://tailscale.com/install.sh>. If `curl` is missing, run `sudo apt install curl`.

   ```bash
   curl -fsSL https://tailscale.com/install.sh | sh
   ```

   If `sudo tailscale up` then says `command not found`, the script stopped before installing, typically because `apt-get update` failed on another, broken package source. Its Tailscale source is already added, so run `sudo apt-get install tailscale` and continue.

2. Sign in:

   ```bash
   sudo tailscale up
   ```

   It prints a URL. Open it in a browser and sign in with Google, Microsoft, GitHub, Apple or another offered provider. The first sign-in creates your tailnet. Remember which account you used: the phone must use the same one.
3. Check: `tailscale status` lists this computer with an address starting `100.`, and it appears on the [Machines page](https://console.tailscale.com/admin/machines).

### C. Turn on HTTPS for your tailnet (once)

1. Open the [DNS page](https://console.tailscale.com/admin/dns) of the admin console.
2. Enable **MagicDNS** if it is not already on.
3. Under **HTTPS Certificates**, select **Enable HTTPS** and accept the notice.

The notice means that the machine's full name (`<machine>.<tailnet>.ts.net`) is recorded in a public certificate log. The pages stay private; only the name is visible. If your computer's name says something you do not want public, rename it on the Machines page before step D.

### D. Publish the pages (on the desktop)

```bash
sudo tailscale serve --bg 8501
tailscale serve status
```

`status` shows an address like `https://<machine>.<tailnet>.ts.net` that forwards to `http://127.0.0.1:8501`. Write it down. It says `tailnet only`: that is right. If the first command prints a link asking you to enable something, open it, approve, and run the command again.

`--bg` keeps it published after you close the terminal and after a reboot (the Console itself still has to be running). Never publish port 8001 (the engine), and never run `tailscale funnel`, which opens the pages to the whole internet.

### E. Install Tailscale on the phone

First make sure the phone has a screen lock.

**iPhone or iPad** (iOS 16 or later):

1. Install **Tailscale** from the App Store.
2. Open it, tap **Get Started**, and allow it to add a VPN configuration (your passcode or Face ID may be asked). Notifications are optional.
3. Tap **Log in** and use the same account as in step B.

**Android** (8.0 or later):

1. Install **Tailscale** from the Google Play Store.
2. Open it, tap **Get Started**, and accept the VPN connection request. Notifications are optional.
3. Tap **Sign in with Google** or **Sign in with other**, and use the same account as in step B.

Then, on either phone:

- The app shows that it is connected and lists your desktop. The VPN switch in the app must be on whenever you use the Console. Only one VPN can be active, so turn off any other.
- Open the address from step D in Safari or Chrome, typing `https://` in front. The first load can take some seconds while the certificate is made.

### If the address does not open

- Phone app: is it connected, and is the desktop listed as online?
- Desktop: does <http://localhost:8501> load, and does `tailscale serve status` still show the address?
- Is the desktop awake? A suspended computer is unreachable. Turn off automatic suspend (Settings → Power) for the check.
- Do both devices show under one account on the Machines page?

## Checks

1. Do setup A to E, then turn Wi-Fi off on the phone and reload.
   - [x] the address opens on the phone and shows the Board, on Wi-Fi and on mobile data
2. On the phone, open a change from the Board.
   - [x] the document is on the first screen, under a dropdown of the changes
3. Pick another change in the dropdown; read its proposal and a delta spec.
   - [x] text is readable, and only wide tables and code scroll sideways
4. With Accept All off, ask the agent to run `git log --oneline -3`, then close the chat with « and wait.
   - [x] the main area says that the agent waits, within a few seconds
5. Open the chat with » and choose Allow once.
   - [x] the whole command is readable, the buttons are easy to hit, and the turn goes on
6. Ask the agent to put a question to you with two options, and answer it.
   - [x] the question and Send answer work with the on-screen keyboard
7. Choose Approve on a document you want to approve.
   - [x] the page says Approved on, with your name
8. Cause another request, lock the phone for a minute, unlock and reload.
   - [x] the same repo and change are shown, with the request still waiting
9. Look at the Specs and Decisions views.
   - [x] each has a dropdown and shows the picked entry below it
10. Read "From a phone" in `docs/DEV/console-design.md`.
    - [x] its steps match what you did

## If something fails

Any unticked box. Note the phone, browser, whether it was held upright, and what you saw; a screenshot helps.

## Clean up

`sudo tailscale serve --https=443 off` on the desktop stops publishing the pages (`sudo tailscale serve reset` clears everything published). Do this only if the desktop should not stay reachable. If the phone is lost, remove it at once on the [Machines page](https://console.tailscale.com/admin/machines).

## Result

- Who and when:
- Commit:
- Model or versions used:
- Failed checks and what you saw:
- Not checked:

## Verdict

<!-- Yours: is this what was wanted? Then sign off above this document in the Console. -->
