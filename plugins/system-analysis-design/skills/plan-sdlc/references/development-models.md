# Development models

The model orders and repeats the SDLC phases. Choose per part of the project.

| Model | Core idea | Fits when | Risk |
|---|---|---|---|
| Waterfall | Phases run once, in sequence | Requirements stable and well understood, high cost of change, fixed contract | Late discovery of misunderstanding |
| V-model | Waterfall with a test level planned for each development level | Safety or compliance, stable interfaces, full verification evidence | As waterfall; tests expose wrong requirements late |
| Iterative | Repeat the whole cycle to improve | Requirements understood only in outline | No usable output until late if iterations are long |
| Incremental | Deliver working parts in sequence | Parts are independent, early value matters | Poor overall structure if architecture is not set first |
| Spiral | Each loop is driven by the biggest risk | Large, costly, high-risk systems | Heavy process, needs risk skill |
| Agile | Short cycles, working software, close collaboration | Change is frequent, users are available, small teams | Weak documentation, scope drift without a backlog owner |
| Prototyping | Show a mock-up to clarify requirements | The interface or needs are unclear | Prototype mistaken for the product |

## Decision rules

1. Stable requirements and high change cost: Waterfall or V-model for that part.
2. Unclear requirements and available users: Prototyping, then Agile or Iterative.
3. Independent deliverable parts: Incremental.
4. Dominant technical or business risk: Spiral, or a risk-driven first iteration inside another model.
5. Regulated work: keep traceability and gate records whatever the model.

## Layers

Do not confuse the layers: SDLC (phases) → model or methodology (order, roles, rhythm) → technique (how to do one task) → notation (UML, BPMN). Agile does not remove analysis techniques; it changes when and how much.

## Checklist

- [ ] The choice is justified by named drivers.
- [ ] A runner-up and the rejection reasons are given.
- [ ] Mixed models are assigned to named parts.
