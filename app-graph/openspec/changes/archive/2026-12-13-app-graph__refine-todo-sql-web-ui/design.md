## Decisions

- **Search below Words, filters below that** (user decision after two layouts): the first attempt put Search at the right of Words; the user preferred it below.
- **Show done removed**: the Status dropdown already offers Done, and the code already showed finished tasks when Status was Done, so the checkbox was redundant.
- **Specificity**: the search-form rule is `.field-form.search-form`, because the generic `.field-form` grid rule in another sheet won over a one-class rule; unit tests cannot see this, so the layout was checked in a browser (empty test database; the Tag dropdown, shown only when tags exist, was not seen).
- **Spelling**: only the visible text becomes Organization; field names and API values keep `organisation`. The phone still says Organisation (open question).

## Findings from the build

- Several builds failed on my own test mistakes (wrong helper name, a missing destructure) and on contract gaps (an import depth in a regenerated component; a line break inside a text node). Each was fixed in the tests or by one contract line.
- A change to a shared style contract regenerates every dependent node, so the diff is large and mostly formatting.
