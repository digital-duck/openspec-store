# Tasks

## 1. Engine

- [x] 1.1 Add repository reads for a workspace's conversations and their events; verify with repository tests, including another workspace's rows not returned and `tests/test_portability.py` passing
- [x] 1.2 Add `chatlog` listing and filtering by repo, change, date and text; verify with tests for a closed conversation, an unregistered repo, a match in a command, non-ASCII text, combined filters and no match
- [x] 1.3 Add turn grouping for one conversation; verify with tests for a finished turn, an unfinished one, denied, refused and auto-accepted counts
- [x] 1.4 Add the two GET routes and client methods; verify with API tests including an unknown session id and that no row changes

## 2. Page

- [x] 2.1 Add the Chat Log page with filters, search and the conversation list; verify with Streamlit AppTest, including the empty states
- [x] 2.2 Show a conversation turn by turn with collapsed actions and the note on what is not recorded; verify with AppTest
- [x] 2.3 Add page links at the top of the sidebar for both pages; verify the Console tests still pass and, in a browser, that switching pages keeps the chat and the sidebar layout intact
- [x] 2.4 Describe the Chat Log in README.md and remove the "no page yet" sentence; verify the text matches the page
