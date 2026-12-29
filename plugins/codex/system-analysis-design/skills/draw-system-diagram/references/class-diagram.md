# Class diagram

Shows the static structure of business concepts or software: classes, attributes, operations and relationships.

## Choose the level

| Level | Contains |
|---|---|
| Conceptual (analysis) | Domain classes, key attributes, relationships; no getters, setters or keys |
| Specification | Interfaces and operations a client sees |
| Implementation | Code classes; generate it from code instead of drawing it by hand |

Default to conceptual in analysis. Do not mix levels.

## Rules

- Class: singular noun. Attribute: `name : Type`. Operation: `name(parameter : Type) : Type`.
- Name every association with a verb and give multiplicity at both ends.
- UML 2.5.1 relationships. **Composition** only for exclusive, life-cycle ownership; avoid aggregation. **Generalisation** must satisfy Liskov substitution, never mere code reuse.
- No foreign keys as attributes: that is data modelling (`erd`).
- Stereotypes: `<<interface>>`, `<<enumeration>>`, `<<abstract>>`.

**Limit:** 9 classes. Beyond that, one chart per package or subject area. A class from another area appears as a name only.

## Template

```mermaid
classDiagram
    class Customer {
        +name : String
    }
    class Order {
        +placedAt : DateTime
        +status : OrderStatus
    }
    class OrderLine {
        +quantity : Integer
    }
    class OrderStatus {
        <<enumeration>>
        AwaitingPayment
        Paid
    }
    Customer "1" --> "0..*" Order : places
    Order "1" *-- "1..*" OrderLine : contains
    Order --> OrderStatus : has
```

## Checklist

- [ ] Multiplicity is stated on both ends of every association.
- [ ] No getters, setters or keys in a conceptual chart.
- [ ] Each composition and generalisation passes its test.
- [ ] Class names match entity names in the `erd` where they overlap.
