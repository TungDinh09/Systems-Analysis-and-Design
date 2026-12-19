# Object diagram

A snapshot of real instances, their attribute values and the links between them at one moment. Use it to test a class diagram or to give sample data. For behaviour over time, use `sequence-diagram` or `state-machine-diagram`.

## Rules

- Name each object `name : Class`. UML underlines it; Mermaid cannot, so keep the `name : Class` form to tell it apart from a class.
- Every link is an instance of an association in the class diagram.
- The link counts satisfy the multiplicities. If a realistic snapshot breaks them, the class diagram is wrong: say so.
- One moment only. State which.

**Limit:** 9 objects.

## Template

```mermaid
classDiagram
    class cust1["cust1 : Customer"] {
        name = "Lan"
    }
    class ord1["ord1 : Order"] {
        status = "Paid"
    }
    class line1["line1 : OrderLine"] {
        quantity = 2
    }
    cust1 --> ord1 : places
    ord1 *-- line1 : contains
```

## Checklist

- [ ] Every link has an association in the class diagram.
- [ ] Multiplicities hold for this snapshot.
- [ ] The moment in time is stated.
