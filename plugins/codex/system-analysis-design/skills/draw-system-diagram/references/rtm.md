# Requirements traceability matrix (RTM)

A table linking each requirement to its origin and to the products made from it, with forward and backward traceability. Not Mermaid: deliver it as a Markdown table.

## Rules

- Every element has a unique ID (`BR`, `SR`, `FR`, `NFR`, `UC`, function, process, data, test).
- Record links when the product is created, not at the end of the project.
- Leave unknown cells empty. Never fill a cell to look complete.
- Read both ways:
  - A requirement with an empty test cell is untested.
  - A product with no requirement above it is probably unnecessary.
  - A change to one requirement shows everything it affects.
- Do not add columns nobody will keep up to date.

**Limit:** 40 rows. Beyond that, one matrix per release or subsystem.

## Template

| BR | SR | FR/NFR | UC/ST | Function | Process | Data | Test | Status |
|---|---|---|---|---|---|---|---|---|
| BR-01 | SR-02 | FR-03 | UC-01 | F2.3 | P2 | D1 | TC-07 | Verified |
| BR-01 | SR-02 | NFR-01 | UC-01 | F2 | P2 | – | | Not tested |

## Checklist

- [ ] Every row has an upward link to a `BR` or `SR`.
- [ ] Every `FR` and `NFR` has a test, or the gap is reported.
- [ ] IDs match the ID map in `index.md`.
