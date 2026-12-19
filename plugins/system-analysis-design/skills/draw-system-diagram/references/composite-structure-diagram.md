# Composite structure diagram

Shows the internal structure of one class or component: the parts that play roles inside it, its ports, and how the parts connect. Draw it only for a complex internal collaboration. Most business systems do not need it.

## Rules

- One containing classifier per chart, named in the title.
- A part is a role in this context: `role : Type [multiplicity]`. It is not every instance of the type.
- Outsiders talk to the classifier only through its ports. A port delegates to a part.
- Every part has at least one connector. A part with none shows no collaboration.
- Do not use it in place of `class-diagram` for the domain model.

**Limit:** 7 parts. Beyond that, open one part as its own chart.

## Template

```mermaid
flowchart LR
    IN(["port: orders"])
    OUT(["port: prices"])
    subgraph OS["Order service"]
        PT1["checkout : Checkout [1]"]
        PT2["pricing : PriceCalculator [1]"]
        PT1 --- PT2
    end
    IN --> PT1
    PT2 --> OUT
```

## Checklist

- [ ] Every part is connected.
- [ ] External access goes through ports.
- [ ] There is a real reason to show internals.
