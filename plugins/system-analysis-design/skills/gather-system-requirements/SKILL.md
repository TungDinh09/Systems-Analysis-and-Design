---
name: gather-system-requirements
description: Elicit, analyse, write, prioritise and check system requirements by interviewing the user and reading their documents. Use when someone describes a system idea, asks to gather or clarify requirements, or needs functional and non-functional requirements, stakeholders, written use cases, user stories, acceptance criteria or a traceability matrix. Also for Vietnamese requests such as "thu thập yêu cầu", "phân tích yêu cầu", "viết đặc tả yêu cầu".
---

# Gather system requirements

Turn what people say they want into requirements that can be traced and tested.

Read [core rules](references/core-rules.md) first, unless they are already in context from another skill in this package.

## Choose the entry point

| The user has | Start at |
|---|---|
| An idea or a problem | Step 1 |
| Documents, notes or a transcript | Step 2, reading the sources before asking anything |
| Rough requirements | Step 3 |
| Finished requirements that need checking | Step 4 |
| Agreed requirements that need detail | Step 5 |

## Steps

1. **Frame.** Establish the problem, the measurable business goal, the boundary, and who is affected. Distinguish stakeholders from actors who use the system.
2. **Elicit.** Follow [elicitation](references/elicitation.md). Interview the user in short rounds, and extract rules, data and terms from their documents.
3. **Analyse and write.** Follow [writing requirements](references/writing-requirements.md). Classify, split, quantify, and assign IDs, sources and parents.
4. **Check.** Run the quality checklist in the same file. Show conflicts and gaps to the user. Play back the result and ask whether it matches their need: well-written is not the same as correct.
5. **Specify, when asked.** Follow [specification](references/specification.md) for use cases, user stories, acceptance criteria or traceability.

Go only as far as the user asked.

## Limits

- You can interview the user, read documents, and prepare interview guides, workshop agendas, surveys and observation sheets. You cannot interview or observe anyone else. Mark what still needs another person's confirmation.
- The user decides priorities and settles conflicts. Offer options with their consequences.
- Do not design the solution here. If the user names a technology, ask whether it is a real constraint or a suggestion.

## Output

Give the requirement table, assumptions, open questions with the person who can answer each, and conflicts. If the system needs structuring next, suggest `decompose-system`.
