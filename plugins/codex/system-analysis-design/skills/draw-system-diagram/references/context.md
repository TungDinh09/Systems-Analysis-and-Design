# Context diagram

Shows the whole system as one process and every external entity it exchanges data with. It is the agreed picture of the boundary.

## Rules

- Exactly one process, numbered 0, named after the system.
- No internal data stores, processes or components.
- Every external entity has at least one flow with the system.
- No flows between external entities: those are outside the scope.
- Flows are nouns, one direction per arrow.
- Include machine systems. Exclude stakeholders who never interact, such as regulators.

**Limit:** 9 external entities. Beyond that, keep a full list in a table and draw one chart per entity group, each with the same process 0.

## Template

```mermaid
flowchart LR
    EX1["EX-01<br/>Customer"]
    EX2["EX-02<br/>Payment provider"]
    S0(("0<br/>Online store"))
    EX1 -->|"Order"| S0
    S0 -->|"Order confirmation"| EX1
    S0 -->|"Payment request"| EX2
    EX2 -->|"Payment result"| S0
```

## Checklist

- [ ] For each entity, both "what do we receive?" and "what do we send?" were asked.
- [ ] Each flow would be accepted as an interface someone must build or use.
- [ ] The DFD level 0, if any, has the same entities and flows.
