# Tasks

Start after `retire-gated-workflow` is done.

## 1. Limits

- [x] 1.1 Add `OPENSPEC_UI_MAX_TURNS` and refuse a turn over it; verify with tests for the default, a bad value, a freed slot after finish, stop and failure, two sends at once, and that a refused message is not logged
- [x] 1.2 Refuse a turn in a busy code folder; verify with tests for the same folder under two names, a subfolder, a linked path and two separate folders
- [x] 1.3 Describe both limits, and what they do not cover, in README.md; verify the text against the tests

## 2. Tabs

- [x] 2.1 Return `last_seq` in the chat view and fetch only new messages in the page; verify with AppTest that earlier messages stay and a new conversation starts empty
- [x] 2.2 Poll while idle and redraw only on a change; verify with AppTest for Accept All, a turn and a new conversation from elsewhere, and no redraw when nothing changed

## 3. Check

- [x] 3.1 In a real browser with two tabs: turn on Accept All and run a turn in one and watch the other; type a half message and open Save exploration in the idle one and confirm they are left alone
