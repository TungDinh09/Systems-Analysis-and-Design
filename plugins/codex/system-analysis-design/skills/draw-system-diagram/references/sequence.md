# Sequence diagram

Shows the messages between participants, in time order, for **one scenario**.

## Rules

- Title it with the use case and the scenario: `Sequence – UC-02 Pay for order, card declined`.
- All participants are at the same level: actor and system; or services and external systems; or objects. The human actor may appear at any level.
- Name each message with a specific operation or piece of data: "Authorise payment (order ID, amount)", not "process".
- Distinguish synchronous calls, asynchronous messages and replies.
- Use `alt` for alternatives, `opt` for optional parts, `loop` for repetition, `par` for parallel work. Nest at most two deep.
- Show what happens when an external call fails or times out, here or in a separate chart.

**Limit:** 7 participants, 20 messages, and one main scenario with up to two short alternatives. Beyond that, draw one chart per scenario, or replace a block with a note that names the child chart.

## Template

```mermaid
sequenceDiagram
    autonumber
    actor C as Customer
    participant S as Online store
    participant P as Payment provider
    C->>S: Submit payment (order ID, card token)
    S->>P: Authorise payment (amount, card token)
    alt Approved
        P-->>S: Approval code
        S-->>C: Order confirmation
    else Declined
        P-->>S: Decline reason
        S-->>C: Request for another payment method
    else No reply within the time limit
        S-->>C: Payment pending notice
    end
```

Arrows: `->>` synchronous call, `-->>` reply, `-)` asynchronous message. Avoid semicolons in message text.

## Checklist

- [ ] It tells one scenario from trigger to result.
- [ ] Every synchronous call has a reply, or it is clear why not.
- [ ] Participants exist in the related structure or context chart under the same names.
