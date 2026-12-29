# Diagram plan

Choose the smallest set of charts that answers the readers' questions. Never propose everything that could be drawn.

## Rules

1. **Start from questions and readers**, not from diagram types. List what each reader must be able to answer, then pick the lightest chart for it.
2. **Evidence gate.** Propose a chart only if the sources already contain its elements (actors, functions, flows, entities, rules). Otherwise list it under *Not yet drawable* with the missing facts.
3. **First batch of at most 6 charts.** Put the rest in a later list. Charts go stale; unneeded ones cost more than they give.
4. **Order by dependency**, parents before children: context → function decomposition → data flow or process → data → behaviour → architecture → traceability.
5. **Extended types only for a named question**: object, communication, interaction overview, timing, composite structure, profile, hierarchy chart. Use a mind map only for early brainstorming.
6. **Count first.** Estimate child charts per proposal using the limit of its type, and say so.
7. **The user confirms by number** before anything is drawn. Record confirmed charts in `index.md` as `planned`.

## Question → diagram

| Question | Type |
|---|---|
| What do we know and not know yet? | `mind-map` |
| Who and what does the system exchange data with? | `context-diagram` |
| What functions does it consist of? | `fdd` |
| How does data move, and where is it stored? | `dfd` |
| Who does which step, in what order? | `swimlane` |
| Who does which step, with events, messages or exceptions? | `bpmn` |
| What order do the steps of one procedure run in? | `flowchart` |
| Which conditions lead to which action? | `decision-table` |
| What information is kept, and how is it related? | `erd` |
| What does each data item mean? | `data-dictionary` |
| Which function touches which data? | `crud-matrix` |
| What goals can each user achieve? | `use-case-diagram` |
| Which parts call each other in one scenario? | `sequence-diagram` |
| What conditions does one object pass through? | `state-machine-diagram` |
| What is the structure of the business concepts or classes? | `class-diagram` |
| Which units run, and how do they connect? | `c4-container` |
| Where does it run, in which network zone? | `deployment-diagram` |
| Why was this design chosen? | `adr` |
| Is every requirement built and tested? | `rtm` |

## Readers

| Reader | Cares about | Usual charts |
|---|---|---|
| Sponsor, leadership | Scope, value | `context-diagram`, `use-case-diagram` |
| Business users | Process, rules | `swimlane`, `bpmn`, `decision-table` |
| Developers | Structure, behaviour | `class-diagram`, `sequence-diagram`, `state-machine-diagram`, `c4-component` |
| Operations, security | Deployment, controls | `c4-container`, `deployment-diagram`, `adr` |
| Testers | Behaviour to verify | `use-case-diagram`, `state-machine-diagram`, `rtm` |
| Compliance, audit | Control, evidence | `rtm`, `dfd` (sensitive flows), `adr` |

## Typical first batches

- **Early analysis:** `context-diagram`, `use-case-diagram`, `fdd`, `dfd` level 0, conceptual `erd`.
- **Detailed analysis:** `sequence-diagram` per important use case, `state-machine-diagram` for life-cycle objects, `decision-table` for rule-heavy logic.
- **Design:** `c4-container`, `deployment-diagram`, then `c4-component` only for complex containers.

These are defaults. The sources and the user's questions decide.

## Plan format

| # | Chart | Question | Reader | Sources | Depends on | Child charts |
|---|---|---|---|---|---|---|

After the table list:

- **Not yet drawable:** chart and missing facts.
- **Later:** charts deferred by rule 3.
- **Assumptions and open questions.**

Then ask which numbers to draw.
