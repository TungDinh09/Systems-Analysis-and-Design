# BPMN and swimlane

Shows who does which step, in what order, with decisions and exceptions. Use a **swimlane** for a simple flow between roles. Use **BPMN** when events, messages between organisations, or the formal notation matter.

## Rules

- One process per chart, with one clear start event and named end events.
- A lane is a role, department or system. Each activity sits in exactly one lane.
- Activities: verb + object. Events: something that happened.
- Label a gateway with a question, and every outgoing branch with its answer.
- A parallel split has a matching join.
- BPMN: sequence flow stays inside one pool; between pools use only message flow (dashed).
- Label the arrows that cross lanes with what is handed over. Handovers are where waiting and loss occur.
- Include the main exceptions: rejection, timeout, system failure.

**Limit:** 6 lanes and 15 activities. Beyond that, collapse a group of steps into one sub-process marked `[+]`, and draw it as a child chart. The child starts and ends at the same events as the collapsed step.

## Template (swimlane)

```mermaid
flowchart LR
    subgraph L1["Customer"]
        S(["Order needed"]) --> A1["Submit order"]
        E1(["Order confirmed"])
        E2(["Order rejected"])
    end
    subgraph L2["Online store"]
        B1["Check stock"] --> G1{"In stock?"}
        G1 -->|"Yes"| B2["Confirm order"]
        G1 -->|"No"| B3["Reject order"]
    end
    A1 -->|"Order"| B1
    B2 -->|"Confirmation"| E1
    B3 -->|"Reason"| E2
```

Shapes: stadium = event, rectangle = activity, diamond = exclusive gateway, `{"+"}` = parallel gateway, `-.->` = message flow between pools.

## Checklist

- [ ] Every path reaches an end event.
- [ ] Every branch is labelled, and the branches cover all cases.
- [ ] No activity is in two lanes or none.
- [ ] If a decision combines several conditions, a decision table replaces nested gateways.
