# Design

## Context

See proposal.md for motivation. The pages are Streamlit 1.66. The Console page (`ui/console_page.py`) puts the repo controls and the chat in the sidebar, which Streamlit turns into a closed drawer on small screens, and shows Specs, Changes and Decisions as `st.columns` list and content, which stack below 640 px. The board already has a `max-width: 640px` rule. The server does not know the browser's width. These findings come from reading the code; the pages have not been looked at on a phone.

## Goals / Non-Goals

**Goals:** the behaviour in `mobile-access`, with the wide layout unchanged.

**Non-Goals:** a second set of pages, device detection, a custom component, and engine or API changes.

## Decisions

**Narrow layout by CSS only, with both variants rendered.** The page always renders the list and the picker, and the waiting notice; a `@media (max-width: 640px)` rule shows one and hides the other. Alternatives: reading the User-Agent (guesses, and is wrong for a resized window) or a `?layout=phone` address (the user must remember it, and every link must carry it). The price is one hidden widget per view and selectors that depend on Streamlit's markup.

**The rules live in `ui/shared.py`** beside `LINK_STYLE`, keyed on `st-key-*` containers where possible, so one place holds what may break on a Streamlit upgrade.

**Picker.** `pick()` also renders a selectbox over the same entries. Its value is set from `?item=` before it is drawn, and a change writes `?item=`, so the address stays the one source of what is shown.

**Waiting notice.** The main area reserves a placeholder above its content, and `show_chat` returns the view it read so the page can fill it. No extra request and no second poller. While a turn runs, `changed()` ignores `pending` because the transcript redraws itself; it has to include it, so that the whole page, and with it the notice, is redrawn when a request arrives or is answered. The notice points to the chat rather than repeating the answer buttons, so there is one place to answer.

**Chat drawer.** On a narrow screen the expanded sidebar takes the full width, the transcript box is shorter so a waiting request is near the top, and the workflow buttons wrap in a row instead of stacking. The collapsed state is left to Streamlit.

**State.** Nothing new is stored. The shown repo, view and item stay in the address; widget values stay in the Streamlit session; conversations and waiting requests stay with the engine and database; documents and decisions stay in the OpenSpec files.

**React swap.** Nothing here blocks it: the changes are layout only, and the engine's payloads are unchanged.

**Reaching the pages.** The pages and engine keep listening on loopback. The phone opens them through the private network's HTTPS publishing, as for any device in `hosted-console`; the same works for a desktop that runs the Console.

## Trial at 390 px (task 1.1)

Done in headless Chrome against a real engine with a scripted agent from the test fakes, since `serve --demo` never asks for permission.

- Worse than the code reading said: the list has a fixed height of 650 px, so the document was not on the first screen at all. Each batch checkbox also took a line of its own.
- Better than expected: a permission request's command was already wrapped in full, with its answers as separate buttons.
- The drawer was 300 px wide. Streamlit marks it with `data-collapsed`, not `aria-expanded`.
- A keyed container's fixed height belongs to the wrapper around it, so the transcript rule names both.
- The box of the change's name clipped a long name (Streamlit's negative bottom margin). Fixed for narrow screens only; a wide screen still clips a name that wraps.
- Tables and code blocks scroll inside their own area and the page does not.

## Risks / Trade-offs

- [Streamlit markup changes and a rule stops applying] → keep rules in one place, prefer `st-key-*` hooks, repeat the phone check after an upgrade.
- [`pytest` cannot see layout] → tests cover what is rendered and the rules' presence; a manual check at 390 px covers the look.
- [A selector does not work as expected] → task 1.1 tries them in a browser first.
- [A phone held sideways is wider than 640 px and gets the desktop layout] → accepted.
- [The browser drops the connection in the background] → the address restores the view and the engine keeps the request; unsent text is lost.
