# Design

## Context

See proposal.md for motivation and explore.md for the findings. The pages are Streamlit and reach the engine from their own server process over HTTP. The engine serves only local host names and origins and has no login. This design is a sketch from reading the code; check it again when the change is taken up.

## Goals / Non-Goals

**Goals:** the same behaviour as the Streamlit pages, including the phone layout of `add-mobile-access`; no weaker protection of the engine than today.

**Non-Goals:** identity and access control; a redesign of the engine's routes.

## Decisions

**A web server between browser and engine.** It serves the built Vue files and forwards `/api` to the engine on loopback. Only it is published, as `hosted-console` requires of the pages. It must itself check the host and origin of requests, because the engine's check no longer sees the browser's. Alternative: publish the engine and let it serve the files, which changes `hosted-console` and widens what the engine accepts.

**Beside Streamlit until parity.** The new front end gets its own command; `openspec-console ui` keeps starting Streamlit. Order: Console page and chat, then board, Chat Log, Settings and setup. Rollback is to keep using `ui`. Alternative: replace all pages at once, which leaves no working fallback.

**Markdown is sanitised.** Documents and agent replies are rendered with raw HTML off or removed, with tests for script injection.

**Polling stays.** The chat asks for events after the last one it has, as today. Server-sent events would be an engine change and can come later.

**Rules belong in the engine.** A rule now in the pages that more than formats a payload moves to the engine rather than being written again in JavaScript.

**Packaging.** The front end is built when the package is released and the files are shipped in it, so installing needs no Node.js.

**State.** Nothing new is stored. Decisions, approvals and documents stay in git and the `openspec/` files; the chat log and turn costs stay in the database; settings stay in the settings file. The shown repo, view and item stay in the address.

## Risks / Trade-offs

- [Injected script reaches the engine through the browser] → sanitise Markdown, check origin in the web server, content security policy.
- [Two front ends drift apart while both exist] → port page by page and do not add features to a page already ported.
- [The UI tests are lost with Streamlit] → each page is ported with tests covering what its Python tests cover.
- [Login added later reshapes the pages] → settle identity first where possible.
- [This sketch is out of date when taken up] → compare it with the code and the specs before writing tasks.

## Open Questions

- Which component library and JavaScript test tool to use.
