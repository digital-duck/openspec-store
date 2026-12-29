# Tasks

Start after `batch-apply-changes` is done.

## 1. Engine

- [x] 1.1 Read the prerequisites from the "Start after" line of a change's `tasks.md`; verify with pytests for none, one, several and a missing file.
- [x] 1.2 Order the ticked changes so ticked prerequisites come first and list order holds otherwise; verify with pytests including a cycle.
- [x] 1.3 Before each queued turn, skip a change whose prerequisite is not done, with the reason, and go on; verify with fake-runner pytests for archived, all ticked, unfinished, unknown and cycle.

## 2. Page

- [x] 2.1 Show skipped changes and their reasons in the queue progress; verify with a Streamlit AppTest.
- [x] 2.2 Describe the order and skipping in README.md; verify the test suite passes.

## 3. Check

- [x] 3.1 In a real browser, tick a change and its prerequisite with Accept All on; check the order, and that an unfinished prerequisite shows the skip reason.
