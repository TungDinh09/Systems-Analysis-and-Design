# Function decomposition diagram (FDD)

A tree of what the system does. A line from parent to child means "consists of".

## Rules

- The root is the system; every other node is a function named verb + object.
- Each node has a hierarchical ID: `F1`, `F1.1`.
- No order, conditions, data or arrows between siblings.
- No project tasks such as "Design database".
- A shared function appears once, marked "(shared)".

**Limit:** 9 children per parent, and 15 nodes in one chart. Beyond that, draw an overview with the first level only, then one child chart per opened function.

If the functions are not known yet, use `decompose-system` to find them first.

## Template

Overview `fdd-online-store.md`:

```mermaid
flowchart TB
    R["0 Online store"]
    R --- F1["F1 Publish products"]
    R --- F2["F2 Take orders"]
    R --- F3["F3 Fulfil orders"]
```

Child chart `fdd-f2-take-orders.md`:

```mermaid
flowchart TB
    F2["F2 Take orders"]
    F2 --- F21["F2.1 Check availability"]
    F2 --- F22["F2.2 Calculate total"]
    F2 --- F23["F2.3 Collect payment"]
```

## Checklist

- [ ] The children of each node cover it completely, with nothing extra.
- [ ] Siblings do not overlap and have comparable detail.
- [ ] Reordering siblings would not change the meaning.
- [ ] Every functional requirement maps to a node.
