# Architecture decision record (ADR)

A short document that records **one** architecture decision with its reasons. Not a diagram: deliver it as a Markdown document, one file per decision.

## Rules

- One decision per record. Number it `ADR-01`, never reuse a number.
- Fill every section; the context and the rejected alternatives are the most valuable parts.
- Express the quality goals as measurable scenarios (stimulus, response, measure), taken from the `NFR`s. "Fast" cannot judge an option.
- Weights in any scoring matrix are agreed with stakeholders and written down.
- Test the riskiest assumption early with a small experiment, and record the result.
- **Never edit an accepted ADR.** If the decision changes, write a new ADR that supersedes it and update the old status to `Superseded by ADR-nn`.

**Limit:** one page.

## Template

```markdown
# ADR-01: Use a message broker between ordering and fulfilment

**Status:** Proposed | Accepted | Superseded by ADR-nn | Rejected
**Date:** YYYY-MM-DD
**Related:** NFR-02, CON-01

## Context
Forces acting on the decision: requirements, constraints, quality scenarios.

## Decision
We will …

## Consequences
Good, bad and risky results, and follow-up work.

## Alternatives considered
| Option | Why not chosen |
|---|---|
```

## Checklist

- [ ] Context, decision, consequences and alternatives are all filled.
- [ ] The quality goals are measurable.
- [ ] Related `NFR`/`CON` IDs are linked.
- [ ] No accepted record was edited.
