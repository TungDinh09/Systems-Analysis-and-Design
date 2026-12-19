---
name: choose-architecture
description: Choose an architecture style. Load before answering any "monolith, microservices, layered, event-driven or SOA?" question, even a quick one; scores options on measurable quality goals and records an ADR ("chọn kiến trúc").
---

# Choose an architecture

Move from quality goals to options to one recorded decision. Never pick a style first and justify it afterwards.

Read [core rules](references/core-rules.md) and [naming rules](references/naming-rules.md) first, unless they are already in context from another skill in this package. Then read [architecture styles](references/architecture-styles.md). For the decision record and C4 charts, hand over to `draw-system-diagram` (`adr`, `c4-context`, `c4-container`, `c4-component`).

## Steps

1. **Collect the drivers** from the user's documents: `NFR`s, constraints (`CON`), business rules, team size, deadline, existing systems. Ask at most three questions per round for what is missing.
2. **Make each important quality goal measurable** as a scenario: stimulus, environment, response, measure. "Fast" cannot judge an option; ask for a number or mark it an assumption.
3. **Rank the goals** with the user and record the weights. If none are agreed, propose a ranking marked as a proposal, ask, and stop before scoring.
4. **List two to four options** that fit the constraints. Include the simplest one.
5. **Score the options** in a weighted matrix against the ranked goals. Give a reason for each score and show the arithmetic. Check whether a change of one point in the top weight changes the winner, and say so. The score supports the judgement; it does not replace it.
6. **Name the trade-offs** the chosen option accepts, and the riskiest assumption to test early with a small experiment.
7. **Write the decision** as an `adr` (one decision per record). Never edit an accepted ADR; write a superseding one.
8. **Hand over** to `draw-system-diagram` for the C4 charts of the chosen structure, and update the trace from the decision to its `NFR`s.

## Output

- Driver table: ID, driver, measure, weight, source or assumption.
- Option and score table with the total.
- Trade-offs and the riskiest assumption.
- The ADR text.
- Open questions.

## Limits

- Style names are labels, not answers: describe what the structure is for this system.
- If no measurable goal exists, stop at step 2 and ask; a matrix over unmeasured goals is decoration.
