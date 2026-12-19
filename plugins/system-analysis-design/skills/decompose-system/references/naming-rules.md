# Naming rules

| Element | Form | Good | Bad |
|---|---|---|---|
| System, subsystem, component | Noun phrase for its responsibility | Order Management | Module 1 |
| Function, process, activity, use case | Verb + object | Verify payment | Payment; Process data |
| Data flow | Noun phrase for the data | Payment request | Send payment |
| Data store | Plural noun or collection | Orders | Save order |
| Entity | Singular business noun | Order | tblOrders |
| Relationship | Specific verb | places | has; relates to |
| State | Condition | Awaiting payment | Check payment |
| Event | Something that happened | Payment received | Receive payment |
| Actor, external entity, lane | Role or system, never a named person | Customer | Anna |

- Use one term per concept across all artifacts. Record synonyms once, then stop using them.
- Avoid empty verbs such as "handle", "process", "manage" when a more exact verb exists.
- Preserve the names and IDs already used in the user's project.

## IDs

| Prefix | Item | Prefix | Item |
|---|---|---|---|
| `SH-01` | Stakeholder | `UC-01` | Use case |
| `EX-01` | External entity | `ST-01` | User story |
| `BR-01` | Business requirement | `F4.2` | Function |
| `SR-01` | Stakeholder requirement | `P5.1` | DFD process |
| `FR-01` | Functional requirement | `D1` | Data store |
| `NFR-01` | Non-functional requirement | `RULE-01` | Business rule |
| `CON-01` | Constraint | `ASM-01` | Assumption |
| `ADR-01` | Architecture decision | `W1.1` | Work package |

- IDs are unique and permanent. Never reuse or renumber them after they have been shared.
- Child IDs extend the parent: `F4` → `F4.2` → `F4.2.1`.
- Equal numbers do not imply equal meaning: `F4` and `P5` may be the same thing. Record such links in the ID map; never infer them from numbers.
