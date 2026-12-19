---
name: decompose-system
description: Decompose a system, project or module into parts with clear boundaries and interfaces. Use to modularise, set scope, build a function tree or review a split ("phân rã hệ thống", "chia module").
---

# Decompose a system

Produce a structure in which every part has one clear responsibility and the whole still achieves its purpose.

Read [core rules](references/core-rules.md) and [naming rules](references/naming-rules.md) first, unless they are already in context from another skill in this package. Then read [decomposition rules](references/decomposition-rules.md).

## Steps

1. **Frame.** State the purpose in one sentence, the boundary as in/out lists, and the environment. If the purpose or boundary is unknown, ask: every later split depends on them.
2. **Pick the criterion.** Split by function during analysis unless the question calls for another one. Use a single criterion per level.
3. **Split one level.** Name each part and give its responsibility. Compare top-down parts with the known requirements bottom-up: every functional requirement needs a home.
4. **Check the level** for completeness, overlap, cohesion and coupling. Fix it before going deeper.
5. **Get agreement on the first level** when the system is large or the split is debatable. A wrong first level is expensive to correct later.
6. **Open only the parts that need it**, one at a time, and apply the stop rule.
7. **Describe interfaces** between parts using the five interface questions.

When reviewing an existing split, start at step 4 and report each problem with its consequence and a concrete fix.

## Project mode

When the user points to a folder, repository or set of documents instead of describing the system:

1. List the tree, then read only the files that state purpose, scope, actors, requirements or structure: README, `docs/`, requirement files, top-level source folders. Do not read the whole repository.
2. Label the result **as-is** when it is derived from existing code or documents, and **to-be** when it comes from requirements. Do not present one as the other.
3. Run the steps above on what you found. Record each source file next to the part it supports, and list parts that have no source as assumptions.
4. Propose the charts that show the result, following [diagram plan](references/diagram-plan.md): usually `context-diagram` and `fdd`, a `mind-map` only for early brainstorming, and a `hierarchy-chart` only when the user wants program modules from code. A `wbs` is project work, not system structure; propose it only when asked. Present the proposal; drawing is done by `draw-system-diagram`.

## Output

- Purpose, boundary and environment.
- A numbered outline or table: ID, name, responsibility, inputs, outputs, related requirements, open or closed.
- Interfaces between parts.
- Shared functions, and why they are placed where they are.
- Assumptions and open questions.

If the user wants a chart, use `draw-system-diagram`. If it is unavailable, draw a Mermaid tree with at most 9 children per parent and one chart per opened part.
