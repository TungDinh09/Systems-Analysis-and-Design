# Hierarchy chart and structure chart

A tree of **program modules**: a parent module calls its children. This is a design chart. It is not the business function tree (`fdd`), and the two need not match.

A **structure chart** adds the data and control flags passed on each call.

## Rules

- Nodes are modules named verb + object, with IDs `M1`, `M1.1`.
- An edge means "parent calls child". Left-to-right order is presentation only, not call order.
- The top module only coordinates. Leaf modules do the work and each has one functional purpose.
- Structure chart: label each call with the data passed down and back, and mark control flags with `flag:`.
- Show conditional or repeated calls in the label ("if payment due", "for each line").
- No business functions without a module, and no modules without a function they serve.

**Limit:** 9 children per module and 15 nodes per chart. Beyond that, open one module as a child chart.

## Template

```mermaid
flowchart TB
    M0["M0 Run order cycle"]
    M1["M1 Take order"]
    M2["M2 Collect payment"]
    M3["M3 Arrange delivery"]
    M0 -->|"order data"| M1
    M0 -->|"if order accepted: amount, payment result"| M2
    M0 -->|"flag: paid; address, tracking number"| M3
```

## Checklist

- [ ] Each edge names what is passed, in a structure chart.
- [ ] The top module has no business logic.
- [ ] It is not a copy of the FDD.
