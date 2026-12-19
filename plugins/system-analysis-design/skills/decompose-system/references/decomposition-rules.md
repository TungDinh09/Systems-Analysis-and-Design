# Decomposition rules

## Criterion

| Criterion | Question | Use |
|---|---|---|
| Function | What does the system do? | Analysis; the default |
| Data or domain | Which business concepts does it manage? | Data modelling, service boundaries |
| User group | Who uses it? | Groups have very different needs |
| Technical layer | Where does it sit in the stack? | Architecture design only |
| Deployment location | Where is it installed? | Deployment design only |
| Project work | What must be delivered? | A work breakdown, not a system structure |

When splitting by function, name **every** `F` item verb + object at every level: "Notify customers", not "Notifications".

Mixing criteria at one level causes overlap: "Orders", "Database" and "Admin users" are not siblings.

## Size and depth

- 3–9 children per parent is a good range. One child means the level adds nothing. More than nine means a grouping level is missing.
- 3–4 levels are usually enough for a business system.
- Siblings have comparable detail. Uneven depth is fine when only some parts need opening.

## Stop rule

Stop splitting a function when these hold:

- A short paragraph or one business rule describes it fully.
- It has one clear input and one clear output.
- One role performs it at one time.

Always stop when splitting further would only list interface actions such as clicks and fields.

## Cohesion and coupling

- **Cohesion**: everything in a part serves one responsibility. Warning sign: the responsibility needs "and" to join unrelated things.
- **Coupling**: parts depend on each other as little as possible, and through data rather than shared internals or control flags. Warning signs: two parts always change together; one part writes another's data; a circular dependency.

Test a boundary with a likely change: "If the discount policy changes, which parts change?" One is good. Many means the responsibility is scattered.

## Shared functions

If several parts need the same function, define it once under the most natural owner or as its own part, and mark it **shared**. Never duplicate it silently in two branches.

## Checks at every parent

- [ ] The children together cover the parent exactly.
- [ ] No two children own the same responsibility.
- [ ] One criterion is used.
- [ ] Every child directly serves the parent's purpose.
- [ ] Every known requirement maps to a part, and every part to a requirement or a stated reason.
- [ ] Everything entering or leaving the parent enters or leaves some child.
- [ ] No project tasks such as "Test the system" appear as functions.

## Example

`F4 Fulfil order`

| ID | Function | Input | Output | Status |
|---|---|---|---|---|
| F4.1 | Reserve stock | Confirmed order | Reservation | Closed |
| F4.2 | Pack items | Reservation | Packed parcel | Closed |
| F4.3 | Arrange delivery | Packed parcel, address | Tracking number | Open: carrier rules differ |

"Notify customer" is also used by `F2 Take orders`, so it lives once in `F6 Communicate with customers`, marked shared.
