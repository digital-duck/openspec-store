# Design

## Context

Loading lives in one module, `io.py`: `_read` parses and schema-validates one file, `_resolve` merges imports recursively, and
`to_yaml` writes a graph. `validator.py` returns `Issue` lists and `cli.main` maps `OSError`, `ValueError` and `RuntimeError` to
exit 2. The audit findings (F1 to F9, see proposal.md) are all in or next to these paths. The JSON Schema in
`schemas/graph.schema.json` is normative for structure and `tests/test_schema.py` fails if it is stale, so a fix that avoids
touching `schema.py` avoids regenerating it. Behaviour is not frozen by the characterization goldens for these paths, so new
tests are the only guard.

## Goals / Non-Goals

**Goals:**
- Each audit finding is fixed with the smallest change and has a test that fails before the fix.
- `load_graph` stays "parse and merge, do not validate"; structural problems are reported by `validate`.
- The public API (`load_graph`, `validate`, `dump_graph`, `to_yaml`, `Issue`) keeps its signatures.

**Non-Goals:**
- No change to the JSON Schema, the node model, or the layer rules.
- No restriction on import paths (absolute or `..`): zinet does not load untrusted graphs today. Revisit if that changes.
- No fixes in `prettify`, `roundtrip`, `render`, `algorithms` or `vis`; those get their own audits.

## Decisions

**D1. Convert YAML parse errors inside `_read`, and keep a backstop in the CLI (F1).**
`_read` catches `yaml.YAMLError` and raises `ValueError(f"{path}: <problem> at line N, column M")`. `cli.main` also adds
`yaml.YAMLError` to the exceptions it maps to exit 2, because `prettify` and `convert` read YAML through their own code.
*Alternative:* only wrap in `_read`. Rejected: leaves `prettify`/`convert` with the same traceback. The message uses the
parser's `problem` and mark position, not its default text, because that text quotes the offending source lines (see D7).

**D2. Duplicate ids are a load error only across files (F2).**
`_resolve` records which file each id came from and raises only when the two definitions are in different files. Duplicates
inside one file are kept in the merged graph, so `validate` reports `duplicate_id`. `Graph.index()` still raises `ValueError`
on duplicates, so `slice` and `diff` fail with exit 2 on such a graph, which is acceptable: they need unique ids.
`validate` also stops listing the same duplicated id as an orphan once per copy.
*Alternatives:* (a) keep today's behaviour and delete `duplicate_id` from the validator. Rejected: the specification (V1) and the
validator tests promise it, and a graph built in code can still contain duplicates. (b) Make every duplicate a load error and
document it. Rejected: `zinet validate` is the tool people run to learn about problems, so it should report them with exit 1.

**D3. Merge each imported file once, keyed by resolved path (F3).**
`_resolve` keeps a set of resolved paths already merged for the whole load. A path already in the set is skipped. The existing
`stack` still detects true cycles. The two checks are separate: the stack answers "is this file my ancestor", the set answers
"was this file already merged".
*Alternative:* merge twice and ignore identical duplicates. Rejected: it would also hide a genuine copy-paste duplicate in two files.

**D4. Normalise YAML spellings in `_read`, not in the schema (F4, F6).**
Before validation, `_read` turns `version` into `str(...)` when it is a number, replaces `None` for `imports` and the three layer
keys with `[]`, and treats only a `None` document as empty. Any other non-mapping top level raises "top level must be a
mapping". Doing this in `_read` leaves `schema.py` and the JSON Schema unchanged. The supported-version check then sees the
normalised string, so `version: 2.0` is still rejected.
*Alternative:* `BeforeValidator`s on the models. Rejected: it widens what the published schema should accept and forces a
schema regeneration for a loader convenience.

**D5. Round trip keeps `meta` as parsed (F5).**
`to_yaml` still dumps with `mode="json"` for the modelled fields (so enums become plain strings), then puts each node's `meta`
back before YAML dumping, converted by a small helper: dates and datetimes are kept (`yaml.SafeDumper` writes them natively),
dicts and lists are walked, tuples and sets become lists, and any other value takes its JSON form as before. This keeps `meta`
built in code (for example by data-graph) writable, which keeping the raw object would not (`Decimal` raised).
*Alternative:* dump everything with `mode="python"`. Rejected: enum members would need a custom representer.
*Alternative:* reject non-JSON `meta` at load. Rejected: breaks files that load today.

**D6. Repeated dependency is a warning (F8).**
`validate` emits `duplicate_dep` as a warning, so a graph that is valid today stays valid, consistent with how optional checks
were introduced. `docs/SPECIFICATION.md` gets the new warning row, and its layer table is corrected to say applications may
depend on primitives and concepts.

**D7. Errors are built from `loc` and `msg`, never from `input` (F7).**
`_read` formats `ValidationError.errors(include_input=False)` as `path: field.path: message` lines instead of `str(exc)`.
*Alternative:* `hide_input_in_errors=True` in the model config. Rejected: it edits `schema.py`, which makes `test_schema.py`
demand a regenerated schema although nothing structural changed.

**D8. Version 0.3.0.** F2 and F3 change what `load_graph` accepts and rejects, which is more than a patch. The package is
pre-1.0, so a minor bump signals it. Both `pyproject.toml` and `src/zinet/__init__.py` change.

## Risks / Trade-offs

- [A sibling repo catches `ValueError` from `load_graph` to detect duplicates] -> The CHANGELOG entry names this; callers should
  call `validate`. Check each sibling's use of `load_graph` before release.
- [Skipping already-merged files hides a file that was meant to be imported twice with different content] -> Not possible: the
  same path has the same content; different paths with copied content still collide on ids.
- [Hiding input values makes some schema errors harder to read] -> The message keeps the field path and Pydantic's reason, which is
  what is needed to find the line.
- [Duplicates inside one file now reach `slice`, `diff` and `render`] -> They already raise a clear `ValueError` from `index()`
  or are tolerated; tests cover the CLI exit code for each.

## Migration Plan

1. Land the fixes with their tests in the zinet repo, one task at a time.
2. Update CHANGELOG (behaviour changes under a "Changed" heading), bump the version to 0.3.0 in both places.
3. Publish with the project's usual `python -m build && twine upload dist/*`.
4. Rollback: revert and release 0.3.1; there is no data migration.
