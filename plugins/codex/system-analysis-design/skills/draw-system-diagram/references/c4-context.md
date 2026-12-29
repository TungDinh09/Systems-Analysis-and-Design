# C4 context diagram

C4 level 1: scope and dependencies of the system, not technology.

## Rules

- One system in the centre, treated as a black box.
- Include people (also indirect users) and external systems, each with a one-line description.
- Each arrow is one-way, points in the direction of the dependency or initiation, and carries a verb phrase ("Sends payment requests to"), not "uses".
- No containers, databases or message brokers: those belong one level down in `c4-container`.
- Compare with `context-diagram`: that one names the data flows, this one names the purpose of the interaction.
- `C4Context` is experimental in Mermaid and may render differently across versions.

**Limit:** 9 surrounding elements.

## Template

```mermaid
C4Context
    title System context – Online store
    Person(customer, "Customer", "Buys products")
    System(store, "Online store", "Sells products online")
    System_Ext(pay, "Payment provider", "Takes card payments")
    Rel(customer, store, "Places orders using")
    Rel(store, pay, "Sends payment requests to")
```

## Checklist

- [ ] Only the system and its environment appear.
- [ ] Every arrow has a specific verb phrase.
- [ ] Every external element matches the `context-diagram`, if one exists.
