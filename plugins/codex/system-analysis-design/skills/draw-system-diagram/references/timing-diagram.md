# Timing diagram

Shows how the states of one or more participants change along a horizontal time axis, with time constraints. Use it only where timing is tight. Otherwise it adds nothing over `state-machine-diagram`.

**Mermaid has no timing diagram notation.** Do not fake one with a Gantt chart. Deliver a table, and offer another notation such as PlantUML if the user needs a drawn one.

## Rules

- Each participant is in exactly one state at a time, and the states are those of its state machine.
- Mark every duration as **measured** or **assumed**; an assumed value is not a commitment.
- Record messages at the moment they occur.
- Constraints use the form `{d ≤ 5 min}`.

**Limit:** 4 participants and 12 time points.

## Template

| Time | Order | Payment | Event or message | Constraint |
|---|---|---|---|---|
| 0 s | AwaitingPayment | Idle | Customer submits payment | |
| 1 s | AwaitingPayment | Authorising | Order service sends the request | |
| 4 s | Paid | Approved | Provider replies | `{d ≤ 5 s}` (assumed) |

## Checklist

- [ ] State names match the state machines.
- [ ] Every constraint says whether it is measured or assumed.
- [ ] Timing is tight enough to need this.
