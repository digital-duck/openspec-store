Code lives in the work-graph repo (`/home/gongai/projects/digital-duck/work-graph`); run its tests from there.

## 1. Loader

- [x] 1.1 In `src/workgraph/area.py` add a raw-pack loader that reads a pack's YAML, follows `extends` (using the same path/custom/built-in lookup and the legacy-name rule), merges per top-level key (child replaces, omitted inherits, `area` never inherited) and returns the merged dict; guard cycles with the visited chain and raise `ValueError` for cycle and missing base
- [x] 1.2 Make `Area.load` build from the merged dict and keep `_check()` on the result; add an informational `extends` field to `Area`
- [x] 1.3 Make `validate_pack` use the merged dict and return (not raise) problems for cycle and missing base

## 2. Tests (`tests/test_areas.py`)

- [x] 2.1 One test per scenario in the delta: omitted key inherited, set key replaces, name not inherited, three-level chain, cycle, missing base, inherited expectation naming a replaced stage (both `Area.load` and `validate_pack`)
- [x] 2.2 Regression: every built-in pack loads identically to before (compare stages, expectations, processors with a snapshot taken from the current packs)
- [x] 2.3 A user pack named `develop` in `<home>/custom/areas/` becomes the base for a child that extends `develop`

## 3. Docs and check

- [x] 3.1 Document `extends` with a short example and the replace-per-key rule in the area-pack section of `docs/GUIDE/User-Guide.md`; add a `CHANGELOG.md` entry
- [x] 3.2 Run the full work-graph test suite; run `openspec validate "work-graph__add-extends-to-area-packs" --strict --store graph-store`
