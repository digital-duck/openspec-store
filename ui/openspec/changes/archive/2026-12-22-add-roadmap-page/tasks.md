# Tasks

Needs zinet 0.4.0 (`add-openspec-reader`) and `graph-store roadmap` (`add-roadmap-command`, and `add-roadmap-snapshot` for the button).

## 1. Engine

- [x] 1.1 Add a wrapper for `graph-store` (binary setting, timeout, clear errors); tests use a stub binary
- [x] 1.2 Add `GET /roadmap/repos`; API test covers stores and default target repo
- [x] 1.3 Require `zinet>=0.4.0` and add `GET /roadmap` and `POST /roadmap/refresh` returning its plain-data view; API tests cover not-generated with no write, refresh, failures and a `-` repo value

- [x] 1.4 Add `POST /roadmap/snapshot`; API tests cover success, a refused name, an existing snapshot and a name starting with `-`

## 2. Console

- [x] 2.1 Move the review console into its own page and route with `st.navigation`; existing UI tests and `openspec-ui ui` still work
- [x] 2.2 Add the client methods and the Roadmap page with repo picker, path box, Refresh and update time; `AppTest` covers not-generated and error states
- [x] 2.3 Render milestones, specs and unassigned changes; `AppTest` covers planned, ready-to-archive and no-plan cases
- [x] 2.4 Add the snapshot name box and button; `AppTest` covers saved, empty name and refused name
- [x] 2.5 Document the page and its `graph-store` requirement in README; verify the steps as written

## 3. Integration

- [x] 3.1 Refresh store `ui` from a running console and verify the page matches `openspec list --store ui` and the store's specs

## 4. Browsing layout

- [x] 4.1 Add the change list and `GET /roadmap/document`; API tests cover change, published and draft spec, missing file, unknown name and a path outside `openspec/`
- [x] 4.2 Move the controls to the sidebar and add the Milestones, Specs and Changes views with list and document panes; `AppTest` covers each view
- [x] 4.3 Check the page in a real browser against store `ui`
