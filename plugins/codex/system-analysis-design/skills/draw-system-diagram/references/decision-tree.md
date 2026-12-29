# Decision tree

Shows the chain of conditions that leads to an action. Use a decision table instead when the same conditions repeat across branches.

## Rules

- Internal nodes are conditions written as questions. Branches are values of the condition. Leaves are actions.
- Draw a branch for every value. Ranges do not overlap and leave no gap: "under 50", "50 to 79", "80 or more".
- Test the most selective condition first.
- Every path ends in an action.
- Write the rule source (`RULE-01`) next to the condition it implements.
- Not a machine-learning tree.

**Limit:** 4 levels and 12 leaves. If a condition repeats in several branches, switch to `decision-table`.

## Template

```mermaid
flowchart TB
    Q1{"Amount above limit?"}
    Q1 -->|"No"| A1["Process normally"]
    Q1 -->|"Yes"| Q2{"Recipient is new?"}
    Q2 -->|"Yes"| A2["Reject and refer to staff"]
    Q2 -->|"No"| A3["Ask for extra confirmation"]
```

## Checklist

- [ ] The values of each condition cover every case.
- [ ] No overlapping ranges.
- [ ] Each leaf is a concrete action.
