# Use case diagram

Shows which goals each actor can achieve with the system. It is a map of scope; the detail belongs in the written use cases.

## Rules

- Actors are roles or external systems, placed outside the boundary. Primary actors on the left, secondary on the right.
- A use case is a complete goal of value, named verb + object with `UC-01`. It is not a screen action or an internal step.
- No lines between actors, except generalisation.
- **include**: the base *always* performs the included case. The arrow goes from the base **to** the included case.
- **extend**: the extension happens *only under a condition*. The arrow goes from the extension **to** the base.
- Do not use include or extend to break functions down. That is an FDD.

**Limit:** 9 use cases. Beyond that, draw an overview of actors and use case groups, then one child chart per group or per primary actor.

## Template

```mermaid
flowchart LR
    A1["Actor: Customer"]
    A2["Actor: Payment provider"]
    subgraph SYS["Online store"]
        UC1(["UC-01 Place order"])
        UC2(["UC-02 Pay for order"])
        UC3(["UC-03 Apply voucher"])
    end
    A1 --- UC1
    UC2 --- A2
    UC1 -.->|"include"| UC2
    UC3 -.->|"extend: voucher entered"| UC1
```

## Checklist

- [ ] For each use case an actor starts, that actor would say "I am done" when it finishes.
- [ ] Include and extend arrows point the right way.
- [ ] Every use case links to at least one actor, directly or through include or extend.
- [ ] Actors match the external entities of the context diagram, or the difference is explained.
