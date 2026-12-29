---
name: plan-sdlc
description: Choose a development model or plan the SDLC. Load before answering any "waterfall, agile, V-model, spiral or prototype?" question, TELOS feasibility check, or phase, conversion or maintenance plan, even a quick one ("chọn mô hình phát triển", "đánh giá khả thi").
---

# Plan the life cycle

Fit the development approach to the project's risks, then say which analysis outputs each phase must produce.

Read [core rules](references/core-rules.md) first, unless they are already in context from another skill in this package. Then read [SDLC phases](references/sdlc-phases.md) for phase questions, outputs and gates, and [development models](references/development-models.md) when choosing or comparing models. Read both only when the request needs both.

## Steps

1. **Collect the drivers**, at most three questions per round: how stable and well understood the requirements are, how costly a mistake is (safety, money, law), team size and experience, user availability, delivery deadline, and any fixed contract. Take answers from the user's documents first; mark everything else as an assumption.
2. **Choose per part, not per project.** Rate each model against the drivers (fits, partly, conflicts) using the fit table, and name the driver behind each rating. Different parts may use different models. Give the top choice, one runner-up and the reason each other model lost.
3. **Place the work.** Map the phases to concrete outputs for this project and name the gate that closes each phase.
4. **Check feasibility** when a go or no-go is open: use TELOS for each option, including "do nothing". State the evidence for each dimension, or mark it **unknown**. Never supply costs, benefits or an ROI the sources do not contain; ask for them.
5. **Plan conversion and maintenance** only when asked or when the project replaces an existing system.
6. **Link to the analysis work.** List which charts and documents belong to the analysis and design phases, then hand over to `gather-system-requirements`, `decompose-system` or `draw-system-diagram`. Do not draw here.

## Output

- Drivers and assumptions.
- Model decision table: model, fit, risks, verdict.
- Phase table: phase, key question, outputs, gate, owner.
- Feasibility table when requested.
- Open questions.

## Limits

- A rating is a judgement. If a driver is unknown, say which answer would change the choice.
- A model name does not change the need for requirements, analysis and design; it changes the order, size and review points.
