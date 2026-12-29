# Flowchart

Shows the control flow of **one** procedure: steps, decisions and loops. Use a swimlane when several roles take part.

## Rules

- One start; every path reaches an end.
- Symbols: ISO 5807.
- A decision has at least two outgoing branches, each labelled.
- A loop returns to an earlier step and has an exit condition.
- Steps: verb + object. Structured programming only (sequence, selection, repetition).
- Move a block of steps into a named sub-procedure and a child chart instead of making the chart long.

**Limit:** 15 steps. Beyond that, split with sub-procedures.

## Template

```mermaid
flowchart TB
    S(["Start"]) --> I[/"Enter order"/]
    I --> A["Check stock"]
    A --> D{"In stock?"}
    D -->|"Yes"| P[["Collect payment"]]
    D -->|"No"| R["Reject order"]
    P --> E(["End"])
    R --> E
```

## Checklist

- [ ] No dead ends.
- [ ] Every diamond branch is labelled.
- [ ] Every loop can exit.
- [ ] Sub-procedures have their own chart or are listed as open.
