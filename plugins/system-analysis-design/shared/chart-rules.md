# Chart rules

## One chart, one question, one zoom level

State the question and the reader before drawing. Do not mix zoom levels in one chart.

| Zoom | Shows | Typical charts |
|---|---|---|
| Z0 Context | The system as one box and its environment | Context diagram |
| Z1 Subsystems | Major parts | DFD level 0, FDD first level |
| Z2 Functions | Functions inside one part | DFD level 1, FDD second level |
| Z3 Detail | Steps, attributes, rules | Process detail, logical ERD |

Zoom is not the DFD level number: DFD level 0 is Z1. A tree chart (FDD) may show a parent and its children together, because the levels are explicit.

Do not mix viewpoints either: static structure, flow, interaction, state, and data flow are separate charts. Describe *what* the system does before *how* it is built, and do not put technology choices in analysis charts.

## Split large charts into child charts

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
