# Tasks

## 1. Engine queue

- [x] 1.1 Add a per-repo batch queue that runs the given changes in order through the existing single-turn path, each in a new agent session with that change selected; verify with a pytest using the fake runner (order, one at a time, fresh session per change).
- [x] 1.2 Stop the queue when a turn fails, is stopped or errors, and cancel the remaining changes on Stop; verify with pytests for each of the three and for Stop during the first turn.
- [x] 1.3 Report queue progress (current change, position, total, per-change result including not run) in the chat view, and drop the queue on restart; verify with a pytest that reads the view mid-batch.

## 2. API and client

- [x] 2.1 Add the call that starts a batch (repo, ordered change names), rejecting names that are not in-progress changes of that repo and a batch while a turn runs; verify with pytests on the API.
- [x] 2.2 Add the matching method to `ApiClient`; verify with a client test.

## 3. Console page

- [x] 3.1 Show a checkbox beside each in-progress change in the Changes list and none for other states; verify with a Streamlit AppTest.
- [x] 3.2 Make Apply start the batch when two or more are ticked (hint says how many), and act as before otherwise; verify with AppTests for none, one and several ticked.
- [x] 3.3 Show the progress line and where a stopped queue ended, and the Accept All warning when it is off; verify with AppTests.

## 4. Check

- [x] 4.1 In a real browser on a registered repo, tick two in-progress changes with Accept All on and watch both apply in order, then try Stop and a failing turn.
