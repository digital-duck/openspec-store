# Proposal

## Why

The Specs view of the Console does not match the Changes view, and its chat is wrong. A spec's name and status are plain text where a change's name sits in a light-blue box with its status beside it. Specs are listed alphabetically, so drafts and specs being modified, the ones that need attention, are mixed in with published ones. And when a spec is selected the chat in the sidebar says "No change selected, phase: explore", which is wrong: the developer is looking at something, and the agent is not told what.

## What Changes

- The Specs view shows the selected spec's name in a light-blue box, like the change name in the Changes view, with its state and related changes to the right of the box.
- The list of specs is ordered by state: draft first, then published and being modified, then published. Within a state, specs stay in natural name order.
- Selecting a spec sets the chat's context. The chat header names the spec instead of saying no change is selected, and each message tells the agent which spec is selected, its state and the changes that touch it. When several changes touch the spec and the request needs one, the agent asks which.
- The conversation stays the repo's own conversation: a spec has no worktree, and the chat does not move to a change when a spec is selected. A phase is not shown for a spec.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `roadmap-page`: the Specs view's layout and the order of its list.
- `agent-console`: the chat's context when a spec is selected.

## Impact

- `ui/console_page.py` (`show_specs`, `content`) and `ui/chat_panel.py` (header and the call to the engine).
- `api.py`, `chat.py` and `ui/client.py`: an optional `spec` carried with a chat message and a chat view.
- Tests for the Specs view and for the note sent to the agent.
- No change to the database, the roadmap file or the store tool.
