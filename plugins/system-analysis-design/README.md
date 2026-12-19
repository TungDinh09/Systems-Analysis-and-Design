# System Analysis & Design skills

Agent skills and slash commands for Claude Code, Codex, Gemini CLI, Cursor and Antigravity. Status: only Claude Code is load-tested; support for Codex, Gemini CLI, Cursor and Antigravity follows their documentation and is untested.

| Skill | Use it to |
|---|---|
| `gather-system-requirements` | Interview, analyse, write and check requirements; propose which diagrams to draw |
| `decompose-system` | Split a system or a project into parts with clear boundaries |
| `draw-system-diagram` | Choose, name, draw and split 33 kinds of diagram in Mermaid |
| `plan-sdlc` | Place work in SDLC phases, run a feasibility check, choose a development model |
| `choose-architecture` | Turn quality goals into scenarios, compare styles in a weighted matrix, record an ADR |
| `track-system-analysis` | Verify the drawn charts and keep `docs/analysis/index.md` up to date |

## Commands

40 manual-only commands: one per diagram type (33), five groups (`uml`, `c4`, `process-models`, `data-models`, `decomposition-charts`), `diagram-plan` and `analysis-status`. The full table is in [COMMANDS.md](COMMANDS.md).

| Tool | Form |
|---|---|
| Claude Code | `/system-analysis-design:dfd docs/requirements.md` (the bare `/dfd` is not resolved) |
| Gemini CLI | `/dfd docs/requirements.md` |
| Codex | `$draw-system-diagram dfd docs/requirements.md` |
| Cursor | `/draw-system-diagram dfd docs/requirements.md` |
| Antigravity | `/draw-system-diagram dfd docs/requirements.md` (the plugin documentation lists no `commands/` component, so do not expect `/dfd`) |

- A type command draws one chart. A group command only writes a plan; drawing starts after you confirm the numbers.
- Charts go to `docs/analysis/diagrams/`, tracked in `docs/analysis/index.md` (Title, Type, File, Parent, Status, Sources).
- Commands are hidden from the model (`disable-model-invocation`), so they add almost no always-on tokens (see [Token cost](#token-cost)).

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

**Antigravity**

With the Antigravity CLI:

```
agy plugin validate ./plugins/system-analysis-design
agy plugin install ./plugins/system-analysis-design
```

With the app only, copy the plugin folder (PowerShell):

```
New-Item -ItemType Directory -Force "$HOME\.gemini\config\plugins"
Copy-Item -Recurse -Force .\plugins\system-analysis-design "$HOME\.gemini\config\plugins\"
```

On macOS or Linux:

```
mkdir -p ~/.gemini/config/plugins
cp -R ./plugins/system-analysis-design ~/.gemini/config/plugins/
```

To install the skills without the plugin, copy the folders inside `skills/` into one of these:

| Folder | Scope |
|---|---|
| `<project>/.agents/skills/` | One project |
| `~/.gemini/config/skills/` | All projects, Antigravity only |
| `~/.agents/skills/` | All projects, shared with other tools that read this folder |

Use either the plugin or the copied skills, not both. A copy does not update itself: copy or install again after the skills change. See the Antigravity documentation for [skills](https://antigravity.google/docs/skills/) and [plugins](https://antigravity.google/docs/plugins).

**Cursor**, or any tool without its plugin system: copy the folders inside `skills/` into `~/.agents/skills/`. Codex, Gemini CLI and Cursor all read that folder. For one tool, use either this or its plugin, not both, or the skills may be listed twice.

## Manifests

| File | Read by |
|---|---|
| `plugin.json` | Codex, Cursor, Antigravity (Agent Plugins standard) |
| `.claude-plugin/plugin.json` | Claude Code |
| `gemini-extension.json` | Gemini CLI |

The marketplace files are at the repository root, in `.claude-plugin/`, `.agents/plugins/` and `.cursor-plugin/`.

## How rules load

- Always loaded: the skill names, plus their descriptions in most tools.
- When a skill is used: its `SKILL.md`, the core rules (`core-rules.md`), and only the other rule files it needs.
- When a diagram type is chosen: that type's reference only.

| Shared file | Holds | Copied to |
|---|---|---|
| `core-rules.md` | Evidence, framing, splitting, delivery | Every skill |
| `naming-rules.md` | Names and IDs | Every skill except `plan-sdlc` |
| `chart-rules.md` | Zoom levels, child charts | `draw-system-diagram` |
| `index-rules.md` | Titles, files, `index.md` | `draw-system-diagram`, `track-system-analysis` |
| `diagram-plan.md` | Choosing charts | `gather-system-requirements`, `decompose-system`, `draw-system-diagram` |

### Token cost

Measured in Claude Code with Sonnet 5.5 on 2026-12-19, as the difference in input tokens with and without the plugin (no other plugins or MCP servers, three runs each).

| Item | Tokens per session |
|---|---|
| All six skill descriptions | about 635 |
| The 40 commands | about 0 |

With many other plugins installed, the tool may cut descriptions short, so the difference looks smaller.

Do not add `CLAUDE.md`, `AGENTS.md` or `GEMINI.md` here. They can load in every session.

## Change the rules

- Rules for all skills: edit the files in `shared/`, never the copies, then run `python scripts/check_package.py --sync`. Each skill has a copy because some tools let a skill read only its own folder.
- Skill descriptions load in every session, and some tools cut them short: put the trigger words first and keep them brief.
- Rules for one skill or diagram type: edit that skill's `references/`.
- Adding a diagram type or group: edit the registry in `scripts/build_commands.py`, add its reference, then run `--sync`. This regenerates `commands/`, `COMMANDS.md` and `references/catalog.md`.
- Before a release: update the version in all three manifests, then run `python scripts/check_package.py`.
