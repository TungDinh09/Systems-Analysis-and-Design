# CRUD matrix

Shows which process or function creates, reads, updates or deletes which entity. Not Mermaid: deliver it as a Markdown table.

## Rules

- Rows: processes, functions or use cases, using IDs from the other charts. Columns: entities or data stores.
- Fill cells from the DFD flows and the functions' descriptions, not by feeling.
- Checks:
  - Every entity has at least one `C`. If not, data comes from outside, or a process is missing.
  - Every entity has at least one `R`. If not, it may be unnecessary.
  - Ideally one process creates each entity. Several creators mean unclear ownership.
  - `D` matches the retention policy.
  - An empty row or column is a finding: report it.
  - `R` on sensitive data needs an access rule.

**Limit:** 15 rows and 9 columns. Beyond that, one matrix per subsystem.

## Template

| Process | Order | Payment | Product |
|---|---|---|---|
| P1 Record order | C | | R |
| P2 Collect payment | RU | C | |
| P3 Arrange delivery | RU | R | R |

## Checklist

- [ ] Every cell is justified by a flow or a function.
- [ ] Every column has a `C` and an `R`, or the gap is explained.
- [ ] Empty rows and columns are listed.
