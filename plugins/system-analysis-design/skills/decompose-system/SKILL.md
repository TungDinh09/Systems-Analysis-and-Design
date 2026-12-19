---
name: decompose-system
description: Break a system, module or problem into subsystems, functions and components with clear boundaries, ownership and interfaces. Use when someone asks to decompose or modularise a system, define its scope or boundary, work out its function tree, or judge whether an existing split is sound. Also for Vietnamese requests such as "phân rã hệ thống", "chia module", "xác định ranh giới hệ thống".
---

# Decompose a system

Produce a structure in which every part has one clear responsibility and the whole still achieves its purpose.

Read [core rules](references/core-rules.md) first, unless they are already in context from another skill in this package. Then read [decomposition rules](references/decomposition-rules.md).

## Steps

1. **Frame.** State the purpose in one sentence, the boundary as in/out lists, and the environment. If the purpose or boundary is unknown, ask: every later split depends on them.
2. **Pick the criterion.** Split by function during analysis unless the question calls for another one. Use a single criterion per level.
3. **Split one level.** Name each part and give its responsibility. Compare top-down parts with the known requirements bottom-up: every functional requirement needs a home.
4. **Check the level** for completeness, overlap, cohesion and coupling. Fix it before going deeper.
5. **Get agreement on the first level** when the system is large or the split is debatable. A wrong first level is expensive to correct later.
6. **Open only the parts that need it**, one at a time, and apply the stop rule.
7. **Describe interfaces** between parts using the five interface questions.

When reviewing an existing split, start at step 4 and report each problem with its consequence and a concrete fix.

## Output

- Purpose, boundary and environment.
- A numbered outline or table: ID, name, responsibility, inputs, outputs, related requirements, open or closed.
- Interfaces between parts.
- Shared functions, and why they are placed where they are.
- Assumptions and open questions.

If the user wants a chart, use `draw-system-diagram`. If it is unavailable, draw a Mermaid tree that follows the core rules, with one chart per opened part.
