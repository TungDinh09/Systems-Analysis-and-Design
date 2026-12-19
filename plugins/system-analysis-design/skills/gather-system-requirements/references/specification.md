# Specification

Write only the form the user needs. Use cases suit interactions with many exceptions; user stories suit iterative delivery.

## Use case

A use case is one goal of value to an actor, not a screen action. "Place order" qualifies; "Click Submit" does not.

| Field | Content |
|---|---|
| ID and name | `UC-01` verb + object |
| Primary and secondary actors | Who starts it; whom the system calls |
| Preconditions | What is already true |
| Trigger | The starting event |
| Main flow | Numbered steps, one action each, by the actor or the system |
| Alternative flows | Branches that still reach the goal, numbered from the step (`3a`) |
| Exception flows | Branches that fail the goal |
| Postconditions | Guaranteed on success; minimum guaranteed on failure |
| Related | `FR`, `NFR`, `RULE` IDs |

For every step that calls another system, add an exception for failure or timeout.

## User story

*As a [role], I want [capability], so that [benefit].*

Check INVEST: independent, negotiable, valuable, estimable, small, testable. Split a large story by workflow step, business rule, data variation, or normal versus exception path. Do not split by technical layer, because a layer alone has no user value.

## Acceptance criteria

```gherkin
Given a cart with one item in stock
When the shopper pays successfully
Then the order is confirmed
And the stock count decreases by one
```

Cover the normal case, boundary values (just below, at, and just above a limit) and failures. For a simple rule, a plain statement is enough: "The code expires after 5 minutes."

## Traceability matrix

| BR | SR | FR/NFR | UC/ST | Function | Process | Data | Test | Status |
|---|---|---|---|---|---|---|---|---|

Read it both ways. A `BR` with nothing below it is unmet. An item with no `BR` above it is unjustified. Leave unknown cells empty and report them as gaps.
