# State machine diagram

Shows the life cycle of **one** object: the conditions it can be in, and the events that move it between them.

Draw one only if the object has at least three meaningful states and its allowed actions depend on the state.

## Rules

- Name the object in the title: `State machine – Order`.
- A state is a condition ("Awaiting payment"), not an activity ("Check payment").
- Label transitions `event [condition] / action`. Omit the parts that do not apply.
- One initial state. Every other state is reachable, and every state except a final one has a way out.
- When one event leads to several states, the conditions do not overlap and cover every case.
- Include cancellation, failure and timeout: `after 30 minutes`.

**Limit:** 9 states. Beyond that, group related states into one composite state and draw it as a child chart with the same entry and exit events. If the object has two independent life cycles, such as payment and delivery, draw two charts.

## Template

```mermaid
stateDiagram-v2
    state "Awaiting payment" as AwaitingPayment
    [*] --> AwaitingPayment : order placed
    AwaitingPayment --> Paid : payment received
    AwaitingPayment --> Cancelled : customer cancelled
    AwaitingPayment --> Cancelled : after 30 minutes / release stock
    Paid --> Shipped : parcel handed over
    Paid --> Refunded : cancellation approved / refund payment
    Shipped --> [*]
    Cancelled --> [*]
    Refunded --> [*]
```

## Checklist

- [ ] For each state, "what if this event arrives now?" was asked for the important events.
- [ ] No dead ends, except final states.
- [ ] State names match the status values in the ERD or data dictionary.
- [ ] It is not a disguised process flow.
