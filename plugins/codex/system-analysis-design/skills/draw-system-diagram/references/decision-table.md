# Decision table

A table of conditions and actions. Each rule column is one combination of condition values and the actions that follow. Not Mermaid: deliver it as a Markdown table.

## Rules

1. List the conditions and the number of values of each.
2. Maximum rules = the product of those numbers. Write it down.
3. Fill every combination first, then the actions.
4. Reduce only when two rules have the same actions and differ in one condition: replace that value with `–` (does not matter).
5. Check completeness (covered combinations equal the maximum), no duplicates, and no two rules that match the same case with different actions.
6. Mark impossible combinations and say why.
7. Name the rule source (`RULE-nn`) for each rule or action.

**Limit:** 5 conditions or 32 rules. Beyond that, split into linked tables by group of conditions.

## Template

Maximum rules: 2 × 2 = 4.

| | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| **Amount above limit?** | Y | Y | N | N |
| **Recipient is new?** | Y | N | Y | N |
| **Reject and refer to staff** | X | | | |
| **Ask for extra confirmation** | | X | X | |
| **Process normally** | | | | X |

## Checklist

- [ ] The maximum number of rules was computed and matches the columns.
- [ ] Reductions only merge rules with identical actions.
- [ ] Each rule has exactly one outcome path.
- [ ] Impossible cases are explained.
