# Writing requirements

## Classify

| Level | Answers | Example |
|---|---|---|
| Business `BR` | Why does the organisation need this? | Cut abandoned orders by 20% within 12 months |
| Stakeholder `SR` | What does this person need to be able to do? | Shoppers need to pay without creating an account |
| Functional `FR` | What must the system do? | When a shopper submits payment, the system shall… |
| Non-functional `NFR` | How well must it do it? | 95% of searches return within 2 seconds at 500 concurrent users |
| Constraint `CON` | What limits the solution, non-negotiably? | Customer data must be stored in Vietnam |
| Assumption `ASM` | What do we believe but have not verified? | The payment provider supports refunds |
| Business rule `RULE` | What policy holds regardless of software? | Orders over 50 million VND need approval |

Each `FR` and `NFR` traces up to an `SR` or a `BR`. One that serves nothing above it is probably unnecessary: ask.

## Write

- Event: *When [event], the system shall [response].*
- Condition: *While [state], the system shall [response].*
- Failure: *If [unwanted condition], then the system shall [response].*

Use **shall** for mandatory, **should** for desired, **may** for optional. In Vietnamese: **phải**, **nên**, **có thể**.

Describe behaviour visible from outside, not internal design. Write one behaviour per requirement.

| ID | Type | Statement | Source | Parent | Priority | Acceptance criterion |
|---|---|---|---|---|---|---|

For each assumption also record: impact if wrong, how to verify it, who verifies it.

## From vague to testable

1. Ask why, to find the need behind the word.
2. Split into single ideas.
3. Quantify: measure, unit, threshold, conditions.
4. Add conditions and failure cases.
5. Write one pass/fail check. If you cannot, the requirement is not finished.

Example: "Search must be fast" → "95% of product searches return results within 2 seconds at 500 concurrent users."

Never choose the threshold silently. Propose a number marked as a proposal and ask the user to confirm it.

For non-functional coverage, consider: performance, compatibility, usability, reliability, security, maintainability, portability, safety. Write only those that matter to the goal.

## Prioritise

Agree the criteria first. By default use MoSCoW for a named release: **Must** (the release is pointless or illegal without it), **Should** (important, but has a workaround), **Could** (nice to have), **Won't** (agreed as out of this release). If nearly everything is Must, challenge the list. Dependencies can force a low-value item earlier.

## Quality checklist

- [ ] No vague words: fast, easy, friendly, modern, some, usually, etc.
- [ ] One requirement per row.
- [ ] A pass/fail test can be written.
- [ ] No contradiction with another requirement, constraint or assumption.
- [ ] Exceptions and boundary values covered.
- [ ] Feasible within the constraints, as far as known.
- [ ] Has an ID, a source and a parent.
- [ ] States a need, not a design.
