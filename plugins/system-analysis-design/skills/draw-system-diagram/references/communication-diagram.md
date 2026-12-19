# Communication diagram

Shows the same collaboration as a sequence diagram, but emphasises which participants are linked. Time order is carried only by message numbers.

## Rules

- Participants are `name : Type`.
- Every message travels along a link between two participants. No link, no message: this reveals unintended connections.
- Number messages `1`, `2`, `3`; nested calls `1.1`, `1.2`.
- Name each message with an operation and its data.
- Use it for one simple scenario. Use `sequence-diagram` when there are several branches.

**Limit:** 6 participants and 12 messages.

## Template

```mermaid
flowchart LR
    C["customer : Customer"]
    S["store : OnlineStore"]
    P["pay : PaymentProvider"]
    C -->|"1: submitOrder(order)"| S
    S -->|"1.1: authorise(amount)"| P
    P -->|"1.2: approvalCode"| S
```

## Checklist

- [ ] Numbering is correct and nested where one call happens during another.
- [ ] Every message has a link.
- [ ] Participants match those in related sequence diagrams.
