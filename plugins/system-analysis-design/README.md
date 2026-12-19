# System Analysis & Design skills

Three agent skills for Claude Code, Codex, Gemini CLI and Cursor.

| Skill | Use it to |
|---|---|
| `gather-system-requirements` | Interview, analyse, write and check requirements |
| `decompose-system` | Split a system into parts with clear boundaries |
| `draw-system-diagram` | Choose, name, draw and split diagrams in Mermaid |

Diagram types: context, FDD, DFD, BPMN/swimlane, ERD, use case, sequence, state machine.

## Install

Run these from the repository root.

**Claude Code**

```
claude plugin marketplace add ./
claude plugin install system-analysis-design@sad-skills
```

**Gemini CLI**

```
gemini extensions install ./plugins/system-analysis-design
```

**Codex**

```
codex plugin marketplace add ./
```

Then install the plugin from that marketplace in the app.

**Cursor**, or any tool without its plugin system: copy the folders inside `skills/` into `~/.agents/skills/`. Codex, Gemini CLI and Cursor all read that folder. For one tool, use either this or its plugin, not both, or the skills may be listed twice.

## Manifests

| File | Read by |
|---|---|
| `plugin.json` | Codex, Cursor (Agent Plugins standard) |
| `.claude-plugin/plugin.json` | Claude Code |
| `gemini-extension.json` | Gemini CLI |

The marketplace files are at the repository root, in `.claude-plugin/`, `.agents/plugins/` and `.cursor-plugin/`.

## How rules load

- Always loaded: the skill names, plus their descriptions in most tools.
- When a skill is used: its `SKILL.md` and the core rules.
- When a diagram type is chosen: that type's reference only.

Do not add `CLAUDE.md`, `AGENTS.md` or `GEMINI.md` here. They can load in every session.

## Change the rules

- Rules for all skills: edit `shared/core-rules.md`, never the copies, then run `python scripts/check_package.py --sync`. Each skill has a copy because some tools let a skill read only its own folder.
- Rules for one skill: edit that skill's `references/`.
- Before a release: update the version in all three manifests, then run `python scripts/check_package.py`.
