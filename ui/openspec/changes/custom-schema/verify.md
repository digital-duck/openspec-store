# Verify: custom-schema

## What this covers

Task 4.3: "Read this change's verify tab in the Console, follow it and sign off; verify the entry in `decisions.yaml`".

The tests cover the tabs, the button wording, the sign-off entry, the name on it and a later edit, on a stand-in store. They do not show that your running Console, with your store and your installed `zinet`, does the same, or that the page reads well to you.

## Before you start

About fifteen minutes. Only check 7 makes API calls. Signing off adds an entry to `openspec/decisions.yaml` of the `ui` store, which you commit or discard.

Stop the engine and the pages if they are running, then start them again so they load the new code:

```bash
openspec-console migrate      # needed once for the earlier Pi change
openspec-console serve        # terminal 1
openspec-console ui           # terminal 2
```

## Checks

1. On the Console page pick the repo `openspec-ui`, click the refresh button beside the repo, then open **Changes** and `custom-schema`.
   - [ ] There is a `verify` tab, right after `tasks`, and no `review` tab.
   - [ ] There is one `specs` tab, after `proposal`, with its count and dropdown on one line. Its dropdown lists every delta spec of the change, and picking one shows it without leaving the tab.
2. Pick another change that has no `verify.md`, then come back.
   - [ ] The other change has no `verify` tab.
3. Read this document in the `verify` tab.
   - [ ] It is readable, and these headings suit the hand-offs you have in mind: What this covers, Before you start, Checks, If something fails, Clean up, Result, Verdict.
4. Click **Sign off** above the document.
   - [ ] The line reads "Signed off on <time> by <you>".
   - [ ] `openspec/decisions.yaml` of the `ui` store has an entry with `change: custom-schema` and `document: verify`.
   - [ ] The name is your git `user.name` (or `OPENSPEC_UI_USER_ID` if you set it), not `local`.
5. Add a line under Result below, save, and reload the page (refresh the roadmap if the text does not change).
   - [ ] The line reads "Changed since it was signed off on ...".
6. Sign off again once Result and Verdict say what you want on record.
   - [ ] It reads "Signed off on ..." again.
7. In the chat, press **Design** for a small change you actually want (or a throwaway one), then look at it in **Changes**. This one uses API calls.
   - [ ] There is a `security` tab, the last one, with each risk scored or "No risk found", and no reviewer name filled in.
   - [ ] Any High or Critical risk has a `security-<topic>` change linked from the document.

## If something fails

No `verify` tab after a refresh most likely means the `openspec-store` command loads an older `zinet`: note the output of `pip show zinet` in its environment. For anything else note the step and what the page showed.

## Clean up

Delete the throwaway change of check 7, and any `security-<topic>` change made for it. Commit `decisions.yaml` with the change if you want the sign-off kept.

## Result

- Who and when:
- Commit:
- Model or versions used:
- Failed checks and what you saw:
- Not checked:

## Verdict

<!-- Yours: is this what was wanted? Then sign off above this document in the Console. -->
