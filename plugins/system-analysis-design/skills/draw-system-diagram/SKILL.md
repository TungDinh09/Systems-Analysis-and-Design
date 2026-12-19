---
name: draw-system-diagram
description: Required rules for naming, notation, levels and splitting of system diagrams in Mermaid. Covers context, function decomposition (FDD), data flow (DFD), BPMN or swimlane, ERD, use case, sequence and state machine. Load it before drawing, naming, choosing, reviewing or splitting any of these diagrams, even when the request looks simple, names the type, or wants the answer only in chat. Also for Vietnamese requests such as "vẽ sơ đồ", "đặt tên sơ đồ", "tách sơ đồ".
---

# Draw a system diagram

Produce the smallest chart that answers one question for one reader.

Read [core rules](references/core-rules.md) first, unless they are already in context from another skill in this package.

## Choose the type

If the user named a type, use it, unless it cannot answer their question; then say so and suggest one that can.

| Question | Diagram | Reference |
|---|---|---|
| Who and what does the system exchange data with? | Context | [context.md](references/context.md) |
| What functions does it consist of? | FDD | [fdd.md](references/fdd.md) |
| How does data move, and where is it stored? | DFD | [dfd.md](references/dfd.md) |
| Who does which step, in what order? | BPMN or swimlane | [bpmn-swimlane.md](references/bpmn-swimlane.md) |
| What information is kept, and how is it related? | ERD | [erd.md](references/erd.md) |
| What goals can each user achieve? | Use case | [use-case.md](references/use-case.md) |
| Which parts call each other in one scenario? | Sequence | [sequence.md](references/sequence.md) |
| What conditions does one object pass through? | State machine | [state-machine.md](references/state-machine.md) |

Read **only** the reference for the chosen type. If several types are needed, propose the list and draw them one at a time, from the broadest zoom down.

For a type not listed, such as class, C4 or deployment, apply the core rules and say that this package has no specific rules for it.

## Steps

1. State the question, the reader, the scope and the zoom level.
2. List the elements and connections from the available facts. Ask about gaps that would change the structure; record the rest as assumptions.
3. Count the main elements against the type's limit. If it is exceeded, plan the parent and child charts **before** drawing.
4. Name everything by the core naming rules, and give the chart its title and file name.
5. Draw it in Mermaid.
6. Run the checklist in the type's reference, then check that names and IDs match the related charts.
7. If a Mermaid renderer is available, render the chart and fix any errors. If not, say that it was not rendered.

## Deliver each chart as

````markdown
# <Chart type> – <ID and name of scope>

**Question:** … · **Reader:** … · **Parent:** <link or none>

```mermaid
…
```

**How to read it:** what boxes and arrows mean here, and the one thing to notice.

**Child charts:** links, or none
**Assumptions and open questions:** …
````

Translate the headings into the user's language.

## Mermaid safety

- Use short ASCII node IDs and put the visible text in quotes: `P1("P1<br/>Verify payment")`.
- Never use `end` in lowercase as a node ID.
- Draw two one-way arrows instead of a two-headed arrow when the contents differ.
- Do not rely on colour alone to carry meaning.
- DFD, BPMN and use case diagrams are drawn here as approximations with `flowchart`. Say so when the user needs the formal notation.
