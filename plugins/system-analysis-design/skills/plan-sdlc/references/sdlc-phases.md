# SDLC phases

SDLC is the frame of phases; a development model decides how the frame is ordered. Defects found later cost more, so each gate checks the previous output.

| Phase | Key question | Typical outputs | Gate |
|---|---|---|---|
| Planning and feasibility | Should we do it? | Problem statement, scope, TELOS feasibility, ROI, plan | Go or no-go |
| Analysis | What must the system do? | Requirements, as-is and to-be models, context, DFD, ERD | Approved requirement baseline |
| Design | How will it be built? | Architecture, ADRs, detailed design, data design, interfaces | Design review |
| Implementation | Is it built to the design and requirements? | Code, unit tests, build | Code review, tests pass |
| Testing | Is it right and complete? | Test plan, results, defect log, traceability to requirements | Acceptance criteria met |
| Deployment | How is it put into use? | Conversion plan, training, release | Go-live decision |
| Maintenance | How is it kept and evolved? | Change requests, patches, releases | Change board decision |

## Feasibility (TELOS)

| Dimension | Question |
|---|---|
| Technical | Can we build it with known technology and skills? |
| Economic | Do benefits exceed cost? Use ROI, payback period or NPV with stated assumptions. |
| Legal | Which laws, contracts or standards apply? |
| Operational | Will users and the organisation adopt it? |
| Schedule | Can it be done in the time allowed? |

Compare options, always including "do nothing". Report each dimension as feasible, at risk or unknown, with evidence. Re-check at later gates, when actual figures replace estimates.

ROI = (total benefit − total cost) / total cost. Count recurring operating cost, not only development. Payback is when cumulative benefit equals cumulative cost.

## Conversion strategies

| Strategy | Use when | Risk | Cost |
|---|---|---|---|
| Parallel | The old system can run beside the new and errors are expensive | Low | High |
| Direct (big bang) | The two cannot run together, or failure is cheap | High | Low |
| Pilot | One site or group can try it first | Medium | Medium |
| Phased | The system splits into independent parts | Medium | Medium |

Every plan needs a rollback plan, data migration, training, measurable criteria for widening the release, and a post-implementation review against the expected benefits.

## Maintenance types

| Type | Cause |
|---|---|
| Corrective | Defects |
| Adaptive | Environment change |
| Perfective | New or improved features |
| Preventive | Reduce future failures |

## Analysis outputs by phase

Analysis and design charts belong to phases 2 and 3 in every model. Requirements feed testing, and maintenance feeds planning again.

## Checklist

- [ ] Every output has a phase and a gate.
- [ ] Every TELOS dimension has a status and evidence, or is marked unknown.
- [ ] Assumptions are listed.
