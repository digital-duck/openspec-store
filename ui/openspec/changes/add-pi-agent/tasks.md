## 1. Pi runner and permission check

- [x] 1.1 Add `agent/pi_gate.ts` (free tools, ask for the rest, `AskUserQuestion`, the marker command), include it in the wheel; verify with an opted-in `integration` test that real Pi lists the marker command, and that the built wheel holds the file
- [x] 1.2 Add `agent/pi_runner.py` (start options, LF framing, events, usage sum, model, finish on `agent_settled` or a handled prompt, stop by `abort` then kill) with a fake `pi` script; verify `pytest tests/test_pi_runner.py`
- [x] 1.3 Refuse to send a prompt without the marker command; verify tests for a missing command and a failed start
- [x] 1.4 Apply the permission rule (name and field mapping, free edits inside the folders, protected places, unclear paths ask); verify tests for `..`, symbolic links, `~`, `.git`, `decisions.yaml`, a shell command and a denial

## 2. Sign-in, keys and skills

- [x] 2.1 Build Pi's environment with `pi_key_providers`; verify tests that no key passes by default and only the named one otherwise
- [x] 2.2 Readiness per runner, no Claude check for Pi; verify tests with Claude signed out and Pi ready, and the reverse
- [x] 2.3 Pass missing skills and rewrite `/name` to `/skill:name`; verify tests for a known skill, an unknown command and an ordinary message

## 3. Sessions, hand-over and record

- [x] 3.1 Migration and models for `agent_sessions` and `chat_turn`'s `agent`, `agent_version`, `provider` and `model`; verify a migration test on a database with an existing conversation and turn
- [x] 3.2 Keep a session per agent, resume it, and treat Pi's missing-session error like Claude's; verify `pytest tests/test_chat.py`
- [x] 3.3 Build and log the hand-over; verify tests for Claude to Pi, back again, the size limit and a new conversation
- [x] 3.4 Record agent, version, provider and model of each turn; verify chat tests for Claude, Pi and unknown names

## 4. Settings and documentation

- [x] 4.1 Add `pi` to the runners and installed agents, `pi_model`, `pi_models`, the model list and the effort mapping; verify `pytest tests/test_app_settings.py`
- [x] 4.2 Show Pi and its model on the Settings page; verify `pytest tests/test_ui_settings.py`
- [x] 4.3 Describe Pi in `README.md` and section 14 of `console-design.md` (setup, what asks, keys, hand-over, what a remote model sees); verify the settings named there match the code

## 5. Check with a real Pi

- [x] 5.1 Run `pytest`; verify no new failures against the run before this change
- [ ] 5.2 (owner) Configure an Ollama model in Pi's `models.json` or name a provider; verify `pi --list-models` shows it
- [ ] 5.3 (owner) In the Console, one Pi turn that reads, edits, runs a command and asks a question; verify the command and question wait and the Chat Log shows all of it
- [ ] 5.4 (owner) Switch a running conversation from Claude to Pi and back; verify each knows what the other did
- [ ] 5.5 (owner) Run the same `/openspec-explore` with Claude and with one or two open-weight models; note quality, time and tokens in `evaluation.md` of this change
