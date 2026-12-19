# Index rules

## Chart titles and files

- Title: `<Chart type> – <ID and name of scope>`, for example `DFD level 1 – P5 Collect payment`.
- File: `<type>-<scope-id>-<short-name>.md`, lowercase ASCII with hyphens, for example `dfd-l1-p5-collect-payment.md`. Omit the ID when the scope is the whole system: `context-online-store.md`.

## Files

Follow the project's existing layout. If there is none, use `docs/analysis/` with `requirements/`, `decomposition/`, `diagrams/`, and an `index.md` that tracks the work.

`index.md` holds two tables. Keep the column names exactly; a script reads them.

**Charts**

| Title | Type | File | Parent | Status | Sources |
|---|---|---|---|---|---|

- Title: equals the first heading of the chart file.
- Type: the command name of the diagram type, such as `dfd` or `sequence-diagram`.
- File: path relative to `index.md`.
- Parent: the Title of the parent chart, or `-`.
- Status: `planned`, `drawn`, or `needs-update`.
- Sources: files or requirement IDs the chart is based on.

**ID map**

| ID | Name | Appears in | Same as |
|---|---|---|---|

Record cross-chart links here, such as function `F4` ↔ process `P5`.

Set `needs-update` on every chart affected by a change in its sources. Never delete a row; mark the chart `needs-update` or remove it only when the user says so.

For a single quick chart or a question in chat, answer in chat and create no files unless asked.
