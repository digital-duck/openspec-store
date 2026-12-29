## Context

`Area.load` (`src/workgraph/area.py`) resolves a name or path to one YAML file, builds `Stage`/`Processor` objects and
runs `_check()`. `validate_pack` re-reads the YAML itself to report every problem rather than the first. Both start from
the raw dict, so the natural seam is one function that returns the **merged raw dict**; `Area.load` and `validate_pack`
then work on it unchanged.

## Goals / Non-Goals

**Goals**
- A specialised pack states only its differences from a base.
- Behaviour of existing packs, legacy-name warnings and the "user pack wins" rule do not change.

**Non-Goals**
- Item-level merging, removal of inherited entries, several bases, or several areas on one project.

## Decisions

1. **Per-key replace, not deep merge.** Merging lists forces answers to questions the pack author never asked
   ("does my stage list add to or replace the base's? where do I remove an expectation?"). Replace-per-key is
   predictable and one sentence long. The cost is that a child wanting one more expectation copies the base's list;
   accepted. The real gain of `extends` is inheriting whole keys a child does not care about: `processors` (the code,
   annotation and Claude-memory steps) and `ignore`. A `drop:`/`add:` syntax can be added later without breaking
   packs written now.
2. **Resolve the base with the existing lookup.** Reuse `_resolve_pack`'s order (path, then custom, then built-in), so a
   user's own `develop.yaml` also becomes the base of everything that extends `develop`. That follows the existing
   "yours win" rule; it is stated in the guide so it is not a surprise.
3. **`area` is the one key never inherited.** A child silently taking its base's name would make two packs collide
   as the same area.
4. **Cycle guard by chain list.** Carry the visited pack paths down the recursion; on revisit raise with the chain in
   order. A depth limit is not needed.
5. **Check after merge.** `_check()` already validates stage references; running it on the merged result needs no
   new rule. `validate_pack` returns a message for cycle or missing base so `workgraph utils` tooling can print all
   problems in one pass.
6. **`extends` stays in the loaded `Area` only as a name** (`Area.extends`, informational) so the UI and `doctor` can show
   it; nothing reads it after loading.

## Risks / Trade-offs

- A user's custom `develop.yaml` changes every pack that extends `develop`: intended, documented.
- Replace semantics surprise authors who expect merging: covered by the User Guide example and the scenario
  "Set key replaces, not merges".

## Migration

None. Packs without `extends` load exactly as before.
