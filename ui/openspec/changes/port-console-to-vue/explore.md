# Explore: porting the Console's pages from Streamlit to Vue.js

## What we looked at

Explored on 2026-12-28, from the code and the OpenSpec documents. Nothing was built or tried.

**Size.** The pages (`src/openspec_ui/ui/`) are about 2,000 lines of Python and their tests (`tests/test_ui_*.py`) about 2,250. Both would be rewritten. The engine (`api.py`, 34 routes) is mostly reusable, as the pages were kept thin.

**Rules that live in the pages** and would be ported or moved into the engine: grouping replies for the copy button, the batch button hints and the sort order of changes.

**The browser never talks to the engine today.** The Streamlit server does, and the engine refuses a request addressed to a non-local host (`local_only` in `api.py`). A Vue app runs in the browser, so something must sit between them.

**Agent-written Markdown.** Streamlit does not render raw HTML in it. A Vue app must sanitise it, or a script in a reply or document could call the engine, switch Accept All on and run commands.

**Team use**, the reason given for the port. The front end is the smallest part of it:

| Need for a team | Today | Does Vue help? |
|---|---|---|
| Login and real names | every record has `user_id`, one engine-wide value, `local` | no |
| Who may answer a permission request or approve | no rule | no |
| Each person's agent kept apart | all turns run under one server account | no |
| Credentials for Claude and git | the owner's one sign-in | no |
| Hosting on ECS | running turns are held in memory, so one engine; clones and sessions need lasting storage | no |
| Seeing what teammates do | other changes' turns, without names | a little |
| Many users watching live | every open page polls; Streamlit keeps a server session per browser | yes, not pressing for a small team |

Streamlit can do single sign-on itself (`st.login`, OpenID Connect), so login does not force the move. The engine learning who is asking is needed with either front end.

## What we decided

- The reason to port is team or enterprise use.
- Team use is not approved yet.
- Do not port now. Keep Streamlit for the demo in the first week of January 2027.
- If the demo goes well, revisit this change.

## For further consideration

- The order on revisiting: identity in the engine, then who may do what, then ECS and credentials, then a pilot, then the Vue port shaped by what the pilot shows.
- A narrow first slice (board and document reading) if Vue is made a condition of approval.
- Server-sent events in place of polling.
- Before the demo: the phone check of `add-mobile-access` (task 4.2), if the phone is to be shown.
