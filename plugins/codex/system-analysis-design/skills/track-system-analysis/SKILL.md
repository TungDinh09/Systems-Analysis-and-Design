---
name: track-system-analysis
description: Check analysis charts under docs/analysis for progress, staleness, naming, broken links and balancing. Use for status, after a change or before a review ("kiểm tra sơ đồ", "tiến độ phân tích").
---

# Track and verify the analysis set

Read [core rules](references/core-rules.md), [naming rules](references/naming-rules.md) and [index rules](references/index-rules.md) first. They define what this skill checks.

## Steps

1. **Locate** the analysis folder: the argument, else `docs/analysis/`. If `index.md` is missing, say so and offer to create it from the existing chart files. Do not create it unasked.
2. **Run the script** `scripts/verify_diagrams.py` from this skill's folder, passing the analysis folder:

   ```
   python <this-skill-folder>/scripts/verify_diagrams.py <analysis-folder>
   ```

   It checks files, titles, parents, statuses, file names, duplicate entries, name drift of IDs, element limits and stale sources. It does not judge meaning.
3. **Check what the script cannot**, reading only the charts concerned:
   - Each child DFD is balanced with its parent process: same flows in and out, no new external entity.
   - Context entities equal the entities of DFD level 0, and use-case actors equal the context entities, or the difference is explained.
   - Every functional requirement maps to a function, a use case or a process.
   - Every data store is covered by an entity, and every state name matches the entity's status values.
   - Sequence participants exist in the structure charts under the same names.
   - Names follow the naming rules, and each concept has one name.
4. **Update the index** only for what you verified: set `needs-update` where a source changed. Make no other change unless the user asks.
5. **Report**:
   - Counts of planned, drawn and needs-update charts.
   - Errors, warnings and meaning-level findings, each with the file and a concrete fix.
   - The next planned charts that have no unmet dependency.

Do not claim a chart is correct. Say which checks passed and which were not made.
