---
name: draw-system-diagram
description: Draw, name, plan, split or review system diagrams in Mermaid by shared rules. Load before any context, FDD, WBS, DFD, BPMN, swimlane, flowchart, decision table, ERD, data dictionary, CRUD, UML, C4, ADR or RTM work, even a quick one in chat ("vẽ sơ đồ", "tách sơ đồ").
---

# Draw a system diagram

Produce the smallest chart that answers one question for one reader, and keep the analysis index current.

Read only what the task needs, and skip what is already in context:

- Always: [core rules](references/core-rules.md), [chart rules](references/chart-rules.md), [naming rules](references/naming-rules.md).
- When writing files: [index rules](references/index-rules.md). For a quick chart in chat, answer in chat and create no files unless asked.
- The reference of the chosen type. If the command does not name it, look it up in the [catalog](references/catalog.md).

## Pick the mode

| Mode | When | What happens |
|---|---|---|
| **Single** | A type is named, by the user or by a command | Draw that one type |
| **Group** | A group is named (`uml`, `c4`, `process-models`, `data-models`, `decomposition-charts`) | If the user also names a type in the group, use single mode. Otherwise plan the group, confirm, draw |
| **Plan** | The user asks what to draw, wants "everything needed", or gives a folder or document with no type | Plan, confirm, draw in order |

If the user names a type that has no reference here (for example a Gantt chart), apply the core and chart rules and say that this package has no specific rules for it.

## Gather the input

Use, in this order: what the user passed, `docs/analysis/index.md` and the files it lists, then the document or folder the user named. When reading a folder, list its tree first, then read only the files that name actors, functions, flows, entities, rules or requirements. Do not read a whole repository. If the sources do not contain what the type needs, ask or list the gaps. Never invent them.

## Single mode

1. State the question, the reader, the scope and the zoom level.
2. Read the reference for the type. Read only that one.
3. List the elements and connections from the facts. Ask about gaps that would change the structure; record the rest as assumptions.
4. Count the main elements against the type's limit. If it is exceeded, plan parent and child charts by the chart rules **before** drawing.
5. Name everything by the naming rules. Title: `<Chart type> – <ID and name of scope>`.
6. Draw it.
7. Run the type's checklist, then check that names and IDs match the related charts in the index.
8. Write the file and update `index.md`: add or update the chart's row as `drawn`, add new IDs to the ID map, and mark charts whose sources changed as `needs-update`.
9. If a Mermaid renderer is available, render and fix errors. If not, say it was not rendered.

## Group mode and plan mode

1. Gather the input. In group mode, consider only the types of that group.
2. Follow [diagram plan](references/diagram-plan.md). Present the plan table and stop.
3. After the user confirms by number, draw the confirmed charts in dependency order, one file each, using single mode. Update the index after each one.
4. Finish with the list of what was drawn, what was deferred, and a suggestion to run the `analysis-status` command.

Never draw every type of a group because it exists.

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

Tables, matrices and documents (`decision-table`, `data-dictionary`, `crud-matrix`, `timing-diagram`, `adr`, `rtm`) replace the Mermaid block with the table or document.

Write every heading and label of the wrapper in the user's language, including "How to read it", "Child charts" and "Assumptions and open questions". Do not leave any of them in English.

## Mermaid safety

- Use short ASCII node IDs and put the visible text in quotes: `P1("P1<br/>Verify payment")`.
- Never use `end` in lowercase as a node ID.
- Draw two one-way arrows instead of a two-headed arrow when the contents differ.
- Do not rely on colour alone to carry meaning.
- Chart types without native Mermaid notation are approximations. Say so when the user needs the formal notation.
