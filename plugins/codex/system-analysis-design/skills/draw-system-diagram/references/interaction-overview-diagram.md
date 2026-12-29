# Interaction overview diagram

Shows the control flow between interactions: an activity-style chart whose nodes are references to sequence diagrams. Use it to organise a large set of sequence diagrams. Do not use it for one scenario.

## Rules

- Nodes are interaction references (`ref`) or short inline interactions. Control nodes: start, end, decision, merge, fork, join.
- Every `ref` names a sequence diagram that exists. List its file.
- Keep inline interactions to a minimum, or the overview is lost.
- Guards on decisions are labelled and cover every case.

**Limit:** 9 nodes.

## Template

```mermaid
flowchart TB
    S(("Start")) --> R1[["ref: Sequence – UC-01 Place order"]]
    R1 --> D1{"Payment approved?"}
    D1 -->|"Yes"| R2[["ref: Sequence – UC-02 Confirm order"]]
    D1 -->|"No"| R3[["ref: Sequence – UC-03 Handle declined payment"]]
    R2 --> E(("End"))
    R3 --> E
```

## Checklist

- [ ] Each `ref` points to an existing file listed in `index.md`.
- [ ] There is more than one scenario to organise.
