# Architecture styles

Use as a starting list of options with their trade-offs, not as a ranking.

| Style | Strength | Cost or risk | Fits when |
|---|---|---|---|
| Layered | Simple, familiar, separation of concerns | Changes cut through layers, can become a ball of calls | Small to medium business apps, small team |
| Client-server | Central data and rules, thin clients | Server is a bottleneck and single point of failure | Shared data with many clients |
| Monolith | One deployable unit, simple operation and testing | Whole system scales and fails together | Early product, small team, tight deadline |
| Modular monolith | Monolith with enforced module boundaries, can split later | Needs discipline to keep boundaries | Medium system that may need to split |
| Microservices | Independent deployment and scaling per service, isolation | Network failure, distributed data, high operational cost | Large teams, clear service boundaries, strong isolation or scaling need |
| Event-driven | Loose coupling, easy to add consumers, absorbs bursts | Hard to trace and debug, eventual consistency, ordering | Asynchronous flows, many reactions to one fact |
| SOA | Reusable services with contracts across the organisation | Heavy governance and middleware | Enterprise integration of existing systems |
| MVC | Separates data, presentation and control inside an application | Not a system-level style on its own | The user interface structure of one application |

Styles combine: name which level each one covers (whole system, one deployable unit, the user interface).

## Disqualifiers

- **Microservices** with one small team, a shared database or lock-step releases: this becomes a distributed monolith. Prefer a modular monolith and split out only the part whose isolation or scaling need is proven.
- **Event-driven** where the caller needs the result now: use a synchronous call. Consumers must be idempotent, and the broker needs redundancy.
- **Layered** where every layer only forwards calls (sinkhole), or where the domain must not depend on infrastructure: consider hexagonal.
- **SOA** with business logic in the bus, or reuse as the only reason.
- Layer is not tier: layering does not require several servers.

## Quality scenario

Six parts: source, stimulus, environment, artifact, response, response measure. Example: "When 2,000 concurrent users send requests at peak, the service answers 95 percent of them within 2 seconds."

## Matrix

| Goal | Weight (agreed) | Option A | Option B |
|---|---|---|---|
| Goal 1 | 5 | 2 | 5 |

Score 1 to 5. Total = sum of weight times score. Write the maximum possible total beside it.

## Rules

- Weights are agreed with stakeholders and written down.
- Include the simplest option and say why it loses, if it does.
- A decision needs an ADR when it is costly to reverse or touches several parts: style, communication, data ownership, security boundary, major technology.
- Test the riskiest assumption early with a spike or prototype and record the result.

## Checklist

- [ ] Every goal in the matrix is measurable or marked an assumption.
- [ ] Weights and their source are recorded.
- [ ] The accepted trade-offs are named.
- [ ] The decision is written as an ADR.
