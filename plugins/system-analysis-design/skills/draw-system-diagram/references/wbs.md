# Work breakdown structure (WBS)

A tree of what the **project** must deliver. It describes project work, not system structure: it includes testing, training and data migration, which an FDD never does.

## Rules

- Nodes are **deliverables**, named as noun phrases: "Tested payment module", not "Test payment".
- The 100% rule: the children of each node cover exactly its work.
- IDs: `W1`, `W1.1`.
- Leaves are **work packages**: about 8–80 working hours, one owner, a verifiable result.
- Level 2 splits by deliverable or by life-cycle phase, not both.
- A WBS is not a schedule; no order, dates or dependencies.
- Pair it with a WBS dictionary: scope, deliverable, done criteria, owner, estimate per package.

**Limit:** 9 children per node and 15 nodes per chart. Open one branch per child chart.

## Template

```mermaid
flowchart TB
    R["W0 Online store project"]
    R --- W1["W1 Requirements baseline"]
    R --- W2["W2 Tested order module"]
    R --- W3["W3 Tested payment module"]
    R --- W4["W4 Migrated product data"]
    R --- W5["W5 Staff training pack"]
```

## Checklist

- [ ] Includes non-functional work: testing, training, migration, management.
- [ ] Every name is a deliverable, not an action.
- [ ] No leaf is too large to estimate.
