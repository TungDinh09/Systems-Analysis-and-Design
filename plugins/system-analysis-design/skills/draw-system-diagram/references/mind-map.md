# Mind map

A brainstorming aid: one central topic with branches radiating from it. It helps you think; it is not a specification.

## Rules

- One central topic, named as a noun phrase.
- Main branches come from prompts: Who? What does it do? Which data? Which constraints? Which risks? How is it measured?
- Sub-branches by free association; do not judge or order them while drawing.
- **Review step is mandatory.** Classify every branch as stakeholder, function, data, constraint, risk or measure, and name the formal artifact it feeds (`fdd`, `context-diagram`, `erd`, requirements list).
- Never deliver a mind map as the final description of a system.

**Limit:** 6 main branches, 3 levels, about 30 nodes. Beyond that, make one mind map per main branch.

## Template

```mermaid
mindmap
  root((Online store))
    Who
      Shoppers
      Warehouse staff
    What it does
      Take orders
      Fulfil orders
    Data
      Orders
      Products
    Constraints
      Launch within 6 months
    Risks
      Payment provider outage
    Measures
      Abandoned order rate
```

## Checklist

- [ ] Every main branch answers one prompt.
- [ ] The review step was done and each branch has a target artifact.
- [ ] Nothing in it is presented as a decision.
