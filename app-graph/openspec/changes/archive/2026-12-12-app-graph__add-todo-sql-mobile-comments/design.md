## Context

The backend already computes who may do what and returns it: the list carries `can_write` and each comment carries `can_delete`, so the phone never repeats the role rules. Task comments live under a project, note comments under the note; personal tasks have none.

## Decisions

- **One block, two targets**: `comment_list` takes a `target`, either `{type: 'task', projectId, taskId}` or `{type: 'note', noteId}`, and loads and changes its own comments, like `MemberList` does; the screens only place it. Alternative, state in each screen, rejected: it would be written twice.
- **`comments_api`** (`src/commentsApi.ts`): `listComments(target)`, `addComment(target, body)`, `deleteComment(target, id)`; one module for both targets.
- **The + control** (user decision) sits beside the 'Comments' heading and opens the write box; Post sends the trimmed text, a blank text sends nothing and says 'A comment is needed.'; the box closes after an accepted post.
- **Confirmation before delete** (user decision): `Alert.alert('Delete comment', 'Delete this comment?', [Cancel, Delete])`.
- **Placement**: below the fields and buttons on the project task screen; in read mode only on the note screen (hidden while editing the note).
- **Contracts name every string** and say what a reload must leave alone (the 403 detail stays shown), per the earlier findings; no text, label or hint beyond the contract's.

## Risks

- The task and note screens are regenerated to place the block; their existing tests must stay green.
- Comment bodies up to 4000 characters: the list must wrap, not truncate.

## Findings from the build (2026-12-13)

- Built in three runs (the second was cut off by a usage limit, not a failure), 369 of 369 tests. Run one failed 4: a generated 'Delete note' button had no `button` role because the contract said only "one with accessibilityLabel and text"; and a test of mine cleared a mock after the press instead of before. Lesson: say the role of every button, every time.
- A block that loads on every task and note screen needs its API mocked in every suite that opens those screens (`tests/setup.ts`); and a suite that calls `jest.resetAllMocks()` wipes that default, so it must set it again in its own `beforeEach`.
