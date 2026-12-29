# Design

## Context

The console talks to the engine only over HTTP and holds no business logic. It is a single page (`ui/app.py`). The file `openspec/roadmap.graph.yaml` and its progress numbers are defined by `add-openspec-reader` in the `zinet` store; the command and repo resolution by `add-roadmap-command` in `graph-store`.

## Goals / Non-Goals

**Goals:** present the roadmap as the file states it; a React client could use the same routes unchanged.

**Non-Goals:** recomputing progress; watching files; caching.

## Decisions

**The engine runs the command.** `graph-store` is invoked as a subprocess (binary configurable, argument list, no shell, timeout), like the `openspec` wrapper. Alternative, importing the package, would tie the two installs to one environment.

**zinet loads the file.** The engine returns zinet's plain-data view of the graph, so neither the console nor a later React client joins nodes. Alternative, returning the raw graph, would push that logic into each client.

**Read and refresh are separate.** `GET /roadmap?repo=` finds the file with `--print-path` and returns its content, or "not generated", without writing. `POST /roadmap/refresh` generates it. Opening a page never modifies a repo. `GET /roadmap/repos` returns the registered stores plus the configured target repo, which is the default.

**Snapshot goes through the engine too.** `POST /roadmap/snapshot` passes the repo and name to `graph-store roadmap --snapshot`, which owns the name rules and refuses to overwrite; the engine reports its error unchanged and returns the saved file and the refreshed roadmap. The name is passed as `--snapshot=<name>`, so it cannot be read as another option.

**Documents come from the roadmap.** `GET /roadmap/document?repo=&kind=&name=` reads the paths recorded in the graph for that change or spec; a client never names a file. Only `.md` files inside the root's `openspec/` folder are served. Alternative, scanning the folders again in the engine, would repeat zinet's naming rules. A path that moved since the last Refresh is reported as such. A draft spec is shown from the delta specs of the changes defining it.

**Layout.** Controls and view links are in the sidebar; Specs and Changes are a 20/80 split of list and documents. State emoji are presentation only.

**Where state lives.** `milestones.yaml` and `roadmap.graph.yaml` are files in the OpenSpec root (git). Nothing goes in the database. The selected repo is Streamlit session state only.

**Input safety.** A repo value starting with `-` is rejected. The only writes are the command's own `roadmap.graph.yaml` and snapshot files. The engine stays loopback-only.

**Navigation.** `ui/app.py` becomes the router using `st.navigation`; the console moves to its own page module so `openspec-ui ui` still works. Rendering goes in a roadmap page module; all data arrives ready to show.

**Freshness.** The response carries the file's modification time, shown beside Refresh.

## Risks / Trade-offs

- [`graph-store` missing or too old] → the route returns a clear error naming the requirement; the console page is unaffected.
- [Moving the console into a page breaks its tests] → move first and keep the existing tests passing before adding the page.
- [The `ui` store is not committed automatically after Refresh] → intended; the user commits.

## Migration Plan

Additive routes; no database migration. Revert removes the page.
