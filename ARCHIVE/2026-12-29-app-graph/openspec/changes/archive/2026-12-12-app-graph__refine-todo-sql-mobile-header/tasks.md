## 1. Blueprint
- [x] 1.1 `auth_api` gains `getMe`; `auth_state` exposes `email`; `screen_header` gets Logoff, the email and the optional + control; the four tab screens use it (Tasks toggles its add row); `list_filters` keeps only `TagFilter` and Notes and Contacts drop the scope choice; `appgraph validate` and `order`
## 2. Tests first
- [x] 2.1 Update the tests (Logoff, + controls, no scope choices, email in the header, Tasks add row hidden at first) before building
## 3. Build
- [x] 3.1 Build from the blueprint in a scratch folder, copy in, run Jest and `tsc`
## 4. Docs and check
- [x] 4.1 README steps and findings in design.md
- [x] 4.2 Phone check
