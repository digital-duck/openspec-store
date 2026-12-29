# Tasks

Start after `retire-gated-workflow` and `limit-parallel-turns` are done.

## 1. Engine

- [x] 1.1 Add the settings file module (read, validate, atomic write, precedence and source); verify with tests for no file, unreadable file, a value not offered, extra models and environment precedence
- [x] 1.2 Use the settings for each turn and pass model and effort in both runners; verify with runner tests that the options appear only when set, and that a running turn is unaffected
- [x] 1.3 Record the reported model on the finished event and include it in the Chat Log turns; verify with tests for a turn with and without one
- [x] 1.4 Add agent detection, `GET` and `PUT /settings` and the client methods; verify with API tests including a refused value and a missing Agent SDK

- [x] 1.5 Make the turn limit a setting read for each new turn, 1 to 10; verify with tests for precedence, out of range, raising it, and lowering it below what is running

## 2. Pages

- [x] 2.1 Add the Settings page and its link; verify with Streamlit AppTest that choices save, the turn limit included, sources and agents are shown, and unsupported agents cannot be picked
- [x] 2.2 Show the model in the Chat Log; verify with AppTest
- [x] 2.3 Describe the page and the settings file in README.md; verify the text matches the page

## 3. Check

- [x] 3.1 With real Claude Code: change model between two turns and switch runner between two turns of one conversation; confirm the conversation continues and the Chat Log shows each model
