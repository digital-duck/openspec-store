# Design

## Context

`p_arch` (src/workgraph/processors.py) calls `graphlang.grafu.arch2mmd.validate(data)` when GraphLang is importable,
turns its messages into warnings, then builds an `architecture` node, a `component` node per graph node and edges.
Its own loop tolerates a node that is not a mapping or has no id. `validate` does not: it calls `n.get("id")` on every
node and raises on a string. `p_arch` also calls `layer.get(...)` and `g.get(...)` without checking that a layer or
group is a mapping.

## Goals / Non-Goals

**Goals:**
- A malformed `*.arch.yaml` never aborts a build; it yields a warning that names the file and the cause.
- The parts of the file that are valid are still read.

**Non-Goals:**
- Making GraphLang's `validate` robust. That belongs in its repository; this change only stops depending on it
  being so.
- Reporting every malformed shape separately. One warning per file is enough to point at the problem.

## Decisions

**1. Guard the call, do not pre-check the shape.**
Wrap `_validate(data)` in `try/except Exception` and add `"<rel>: the architecture check could not run
(<ExceptionName>: <first line>)"`. Alternative: check the shape first and warn per problem. Rejected: it copies
GraphLang's schema into workgraph and falls behind when GraphLang changes it. The same cause line format is used by
`_shipped_error_codes`, so the warnings read alike.

**2. Skip non-mapping layers and groups where nodes are already skipped.**
A layer or group that is not a mapping is passed over, as a node that is not a mapping is today. No extra warning:
the guard in decision 1 already reports it when validation fails, and when it does not fail the shape was usable.
Alternative: warn for each skipped item. Rejected as noise for a case the validator reports.

**3. Tests first, from the recorded xfail.**
Turn `test_a_layer_node_that_is_not_a_mapping_is_a_warning_not_a_crash` into a normal test and add a layer that is a
string and a group that is a string. Each asserts the warning text and the valid components that remain.

## Risks / Trade-offs

- [`except Exception` hides a real bug in validate] -> the warning carries the exception name and first line, and
  the pipeline already treats the check as advisory.
- [GraphLang fixes `validate` later and the guard goes unused] -> harmless; the tests that force a crash patch
  `validate` to raise, so they do not depend on its current behaviour.

## Migration Plan

No data or format change. Revert is one commit.
