# Data flow diagram (DFD)

Shows where data comes from, which processes transform it, where it rests, and where it goes. It shows no order and no decisions.

Level convention: context → **level 0** (first breakdown of the system) → **level 1** (breakdown of one process). Some books call the context diagram level 0; follow the user's convention if they have one.

## Rules

- Process: verb + object, `P1`. Children of `P5` are `P5.1`, `P5.2`.
- Flow: a noun. Data store: `D1` and a noun. External entity: a role or a system.
- Every flow starts or ends at a process. Never entity → store, store → store, or entity → entity.
- Every process has at least one input and one output.
- Outputs must be producible from the inputs.
- Across the full set of charts, every store is both written and read.
- No decision diamonds, loops or "then" arrows. Use BPMN or a swimlane for order.
- Keep technology out unless a physical DFD was requested.

**Limit:** 7 processes per chart is the target, 9 the maximum. If one process needs more detail, draw it as a child chart.

## Balancing parent and child

- Every flow in or out of the parent process appears in the child with the same name, or split into parts that are defined in a note.
- The child adds no external entity and no external flow.
- A store used only inside the process may first appear in the child.
- In a child, draw neighbouring processes as plain boxes: `(from P1) Record order`.

Include this table with every child chart:

| Parent flow | Direction | In child | OK? |
|---|---|---|---|

Stop when about half a page of text, or a decision table, would describe the process completely.

## Template

```mermaid
flowchart LR
    EX1["EX-01<br/>Customer"]
    EX2["EX-02<br/>Payment provider"]
    P1("P1<br/>Record order")
    P2("P2<br/>Collect payment")
    D1[["D1 Orders"]]
    EX1 -->|"Order"| P1
    P1 -->|"New order"| D1
    D1 -->|"Unpaid order"| P2
    P2 -->|"Payment status"| D1
    P2 -->|"Payment request"| EX2
    EX2 -->|"Payment result"| P2
    P2 -->|"Order confirmation"| EX1
```

Shapes: square = external entity, rounded = process, double-sided = store.

## Checklist

- [ ] No process has only inputs or only outputs.
- [ ] No flow bypasses a process.
- [ ] All flow labels are nouns.
- [ ] Balanced with the parent chart or the context diagram.
