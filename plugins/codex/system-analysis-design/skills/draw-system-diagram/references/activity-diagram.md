# Activity diagram (UML)

Shows the flow of control, and optionally of objects, between actions: sequence, choice, parallel work, and who is responsible. Prefer `swimlane` or `bpmn` for business processes; use this when you need UML semantics such as flow final or object nodes.

## Rules

- UML 2.5.1 semantics. One initial node. End one parallel branch with a **flow final**, never an activity final.
- Decision guards are labelled and cover every case. Close a fork with a join, not a merge.
- Actions: verb + object. Use partitions (swimlanes) for responsibility.
- Model waiting as a time event, not as a polling loop.
- Show object nodes with their state, for example `Order [Paid]`, when data flow matters.
- Split detail into a call-behaviour action (double-sided box) with its own chart.
- Mermaid approximation: flowchart; fork and join drawn as `+` diamonds. Say so.

**Limit:** 15 actions. Beyond that, use call-behaviour actions and child charts.

## Template

```mermaid
flowchart TB
    S(("Start")) --> A1["Receive order"]
    A1 --> F1{"+ fork"}
    F1 --> A2["Reserve stock"]
    F1 --> A3["Authorise payment"]
    A2 --> J1{"+ join"}
    A3 --> J1
    J1 --> A4["Confirm order"]
    A4 --> E(("End"))
```

## Checklist

- [ ] Every fork has a join, and every decision a merge or an end.
- [ ] Every guard is labelled and the guards cover all cases.
- [ ] Final nodes are the right kind.
