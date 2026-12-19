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

## 4. One chart, one question, one zoom level

State the question and the reader before drawing. Do not mix zoom levels in one chart.

| Zoom | Shows | Typical charts |
|---|---|---|
| Z0 Context | The system as one box and its environment | Context diagram |
| Z1 Subsystems | Major parts | DFD level 0, FDD first level |
| Z2 Functions | Functions inside one part | DFD level 1, FDD second level |
| Z3 Detail | Steps, attributes, rules | Process detail, logical ERD |

Zoom is not the DFD level number: DFD level 0 is Z1. A tree chart (FDD) may show a parent and its children together, because the levels are explicit.

Do not mix viewpoints either: static structure, flow, interaction, state, and data flow are separate charts. Describe *what* the system does before *how* it is built, and do not put technology choices in analysis charts.

## 5. Split large charts into child charts

Create a child chart when any of these is true:

- The chart exceeds the limit in its diagram reference; where none is given, 9 main elements.
- Some elements sit at a deeper zoom level than the rest.
- One element needs its own internals shown to answer a question.
- The chart answers more than one question.

The limits are readability heuristics, not standards. When splitting:

1. Keep the element in the parent as a closed box with its ID.
2. Make one child chart per opened element. Open only the elements that need it.
3. Put the parent's ID and a link in the child, and a link to the child in the parent.
4. **Balance**: everything crossing the parent element's edge appears in the child, and the child adds no new external exchange. If the child reveals a missing one, correct the parent too.

Never shrink or abbreviate content to squeeze it into one chart.

## 6. Naming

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

### IDs

| Prefix | Item | Prefix | Item |
|---|---|---|---|
| `SH-01` | Stakeholder | `UC-01` | Use case |
| `EX-01` | External entity | `ST-01` | User story |
| `BR-01` | Business requirement | `F4.2` | Function |
| `SR-01` | Stakeholder requirement | `P5.1` | DFD process |
| `FR-01` | Functional requirement | `D1` | Data store |
| `NFR-01` | Non-functional requirement | `RULE-01` | Business rule |
| `CON-01` | Constraint | `ASM-01` | Assumption |

- IDs are unique and permanent. Never reuse or renumber them after they have been shared.
- Child IDs extend the parent: `F4` → `F4.2` → `F4.2.1`.
- Equal numbers do not imply equal meaning: `F4` and `P5` may be the same thing. Record such links in the ID map; never infer them from numbers.

### Chart titles and files

- Title: `<Chart type> – <ID and name of scope>`, for example `DFD level 1 – P5 Collect payment`.
- File: `<type>-<scope-id>-<short-name>.md`, lowercase ASCII with hyphens, for example `dfd-l1-p5-collect-payment.md`. Omit the ID when the scope is the whole system: `context-online-store.md`.

## 7. Files

Follow the project's existing layout. If there is none, use `docs/analysis/` with `requirements/`, `decomposition/`, `diagrams/`, and an `index.md` that holds:

- The chart list: title, question answered, parent, link.
- The ID map: function ↔ process ↔ use case ↔ requirement ↔ data store.

For a single quick chart or a question in chat, answer in chat and create no files unless asked.

## 8. Before delivering

Check the artifact against these rules and the specific reference, and fix failures. Then report only:

- What was produced.
- Assumptions and open questions.
- Any rule deliberately broken, and why.
