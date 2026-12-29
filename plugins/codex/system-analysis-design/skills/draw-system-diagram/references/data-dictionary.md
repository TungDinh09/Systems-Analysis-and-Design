# Data dictionary

The central definition of every data element, structure, flow and store. Not Mermaid: deliver it as a Markdown table.

## Rules

- Every name that appears on a DFD, ERD or use case has an entry. Check this both ways: no entry without a use, no use without an entry.
- One concept, one entry. Record synonyms in an *Aliases* column and use the main name everywhere.
- A flow or structure is defined by its components, so a parent flow can be checked against its child flows.
- Each entry has a meaning, not only a name and a type: give the domain (allowed values, units, format).
- Mark sensitive data.
- Update it with every model change.

Structure notation: DeMarco (`=`, `+`, `[ | ]`, `{ }`, `( )`, `* *`).

**Limit:** 40 entries per table. Beyond that, one table per subject area.

## Template

| Name | Kind | Definition | Composition or domain | Aliases | Used in | Sensitive |
|---|---|---|---|---|---|---|
| Payment request | Flow | Request to take payment for one order | `Payment request = Order ID + Amount + [ Card token \| Wallet ID ]` | – | P2, EX-02 | Yes |
| Amount | Element | Money to collect | Decimal, VND, 0 < amount ≤ 500,000,000 | total | Payment request | No |

## Checklist

- [ ] Every flow, store and entity on the charts is defined.
- [ ] No two entries describe the same concept.
- [ ] Domains are stated, not only types.
- [ ] Sensitive items are marked.
