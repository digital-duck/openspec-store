# Proposal

## Why

`work-graph__raise-test-coverage` found that one malformed `*.arch.yaml` aborts the whole build. A layer node that is
not a mapping (`nodes: ["text", {id: ok}]`) makes GraphLang's `arch2mmd.validate` raise `AttributeError`, and
`p_arch` does not catch it. The processor's own loop already skips such nodes, so the file was meant to degrade, not
to crash. The build already promises that an unreadable optional input is reported and the build goes on
("Degraded inputs are reported, not hidden"); a bad architecture file should keep that promise.

## What Changes

- `p_arch` runs GraphLang's validation inside a guard. If it raises, the build adds one warning naming the file and
  the cause (`<file>: the architecture check could not run (AttributeError: ...)`) and still reads the file's valid
  parts.
- `p_arch` skips a layer or group that is not a mapping, as it already skips a node that is not, instead of
  raising.
- The strict `xfail` test recorded in `tests/test_processors.py` becomes a normal test, with one more per malformed
  shape.
- `build-pipeline` gains a scenario under "Degraded inputs are reported, not hidden".

Out of scope: fixing GraphLang's `validate` itself (a separate repository, shared with other tools); the
`senior-watcher` demo and its four failing tests.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `work-graph/build-pipeline`: the requirement "Degraded inputs are reported, not hidden" gets a scenario for a
  malformed architecture graph.

## Impact

- Code: `src/workgraph/processors.py::p_arch` only.
- Tests: `tests/test_processors.py`.
- No format, CLI or area-pack change; a file that is valid today builds exactly as before.
