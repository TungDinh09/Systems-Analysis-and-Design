# Core rules

These rules apply to every analysis artifact. A user's explicit instruction overrides them; record the exception next to the artifact.

## 1. Evidence

- Use only facts from the user, their files, or existing artifacts.
- Ask when a missing fact would change scope, ownership, a business rule, or the structure of a diagram.
- Otherwise continue and record the gap as an assumption (`ASM-01`) with its impact if wrong.
- Never present an invented actor, flow, rule, number, or external system as a fact.
- Write names, labels, and prose in the user's language unless they ask otherwise. Keep IDs, file names, and code identifiers in ASCII.

## 2. Frame the system first

Establish these before decomposing or drawing. Reuse them if they already exist.

| Item | Question |
|---|---|
| Purpose | What result does the system exist to produce, and for whom? |
| Boundary | What does this system control or build, and what does it only talk to? |
| Environment | Which people and systems outside the boundary exchange something with it? |
| Interfaces | What crosses the boundary? |
| IPO | What comes in, by which rules is it transformed, what goes out, what is stored? |

For each interface, record: (1) the two sides, (2) what is exchanged, (3) direction, (4) convention or protocol, (5) behaviour on failure or timeout. During analysis, item 4 may stay open. Item 5 may not be skipped, but may be listed as an open question.

A stakeholder who never interacts with the system is not an external entity.

## 3. Split well

A set of parts is valid only if it is:

1. **Complete**: together the parts cover exactly the parent's scope, no less and no more.
2. **Non-overlapping**: each responsibility has one owner. Shared functions appear once and are marked as shared.
3. **Connected through interfaces**: parts do not reach into each other's internals.

A **component** is a part deliberately left closed: name, one-sentence responsibility, inputs, outputs. Open it into a subsystem only if doing so helps answer the current question.

## 4. Before delivering

Check the artifact against these rules and the references you used, and fix failures. Then report only:

- What was produced.
- Assumptions and open questions.
- Any rule deliberately broken, and why.
