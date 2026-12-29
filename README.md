# Systems Analysis and Design

**English** · [Tiếng Việt](README-vi.md)

This repository has two independent parts:

| Part | What it is | Where |
|---|---|---|
| **Skills** | Agent skills and commands that gather requirements, decompose systems and draw 33 kinds of diagram | [plugins/system-analysis-design/](plugins/system-analysis-design/README.md) |
| **Lessons** | A self-study course in Vietnamese: 9 modules, 126 concepts, one running case study | [modules/](modules/README.md) |

You can use the skills without reading the lessons, and the other way round.

## Install the skills

Claude Code has been tested. For Codex, installing and listing the skills has been tested (CLI 0.180.0). The steps for the other tools follow their documentation.

First get the repository, then run the commands for your tool from its root:

```
git clone https://github.com/TungDinh09/Systems-Analysis-and-Design.git
cd Systems-Analysis-and-Design
```

### Claude Code

```
claude plugin marketplace add ./
claude plugin install system-analysis-design@sad-skills
```

### Gemini CLI

```
gemini extensions install ./plugins/system-analysis-design
```

### Codex

```
codex plugin marketplace add ./
codex plugin add system-analysis-design@sad-skills
```

This installs 46 skills: the six below, plus one for each of the 40 commands, such as `$system-analysis-design:dfd`. Start a new Codex session, then type `$` to choose one.

Codex CLI 0.176 and later show the model only skill names, not descriptions. If Codex does not pick a skill by itself, name it, or set `omit_skill_descriptions = false` under `[features]` in `~/.codex/config.toml`.

### Antigravity

With the Antigravity CLI:

```
agy plugin validate ./plugins/system-analysis-design
agy plugin install ./plugins/system-analysis-design
```

With the app only, copy the plugin folder.

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force "$HOME\.gemini\config\plugins"
Copy-Item -Recurse -Force .\plugins\system-analysis-design "$HOME\.gemini\config\plugins\"
```

macOS or Linux:

```bash
mkdir -p ~/.gemini/config/plugins
cp -R ./plugins/system-analysis-design ~/.gemini/config/plugins/
```

### Cursor and other tools

Copy the folders inside `plugins/system-analysis-design/skills/` into one of these:

| Folder | Scope |
|---|---|
| `~/.agents/skills/` | All projects; read by Cursor, Codex, Gemini CLI and Antigravity |
| `<project>/.agents/skills/` | One project |
| `~/.gemini/config/skills/` | All projects, Antigravity only |

For each tool, use either the plugin or the copied skills, not both, or the skills may be listed twice. Copies do not update themselves: copy again after the skills change.

## Use the skills

Open the project you want to analyse and describe the task, or name a skill:

| Skill | Use it to | Related lessons |
|---|---|---|
| `gather-system-requirements` | Interview you, then write and check requirements | [M4](modules/M4-ky-nghe-yeu-cau/README.md) |
| `decompose-system` | Split a system or project into parts with clear boundaries | [M2](modules/M2-phan-ra-he-thong/README.md) |
| `draw-system-diagram` | Choose, draw, name and split diagrams in Mermaid | [M2](modules/M2-phan-ra-he-thong/README.md), [M5](modules/M5-mo-hinh-quy-trinh/README.md)–[M8](modules/M8-kien-truc/README.md) |
| `plan-sdlc` | Check feasibility and choose a development model | [M3](modules/M3-sdlc/README.md) |
| `choose-architecture` | Compare architecture styles and record the decision | [M8](modules/M8-kien-truc/README.md) |
| `track-system-analysis` | Check progress, names, links and consistency of the charts | [M9](modules/M9-tich-hop/README.md) |

A typical order in Claude Code:

```
/system-analysis-design:gather-system-requirements <your idea or a document>
/system-analysis-design:diagram-plan <requirements file>
/system-analysis-design:analysis-status
```

`diagram-plan` only proposes charts; drawing starts after you confirm the numbers. Charts are saved in `docs/analysis/` of the project you have open.

All 40 commands, and how to call them in each tool, are in [COMMANDS.md](plugins/system-analysis-design/COMMANDS.md).

## Find the knowledge

The lessons are written in Vietnamese. Start with the [roadmap](modules/roadmap.md), or go straight to a topic:

| Folder | Topic |
|---|---|
| [M1-tu-duy-he-thong](modules/M1-tu-duy-he-thong/README.md) | Systems thinking: system, boundary, input–process–output, feedback |
| [M2-phan-ra-he-thong](modules/M2-phan-ra-he-thong/README.md) | Decomposition: cohesion, coupling, context diagram, FDD, WBS |
| [M3-sdlc](modules/M3-sdlc/README.md) | Development life cycle: phases, Waterfall, Spiral, Agile, prototyping |
| [M4-ky-nghe-yeu-cau](modules/M4-ky-nghe-yeu-cau/README.md) | Requirements: elicitation, use cases, user stories, RTM |
| [M5-mo-hinh-quy-trinh](modules/M5-mo-hinh-quy-trinh/README.md) | Process models: flowchart, DFD, BPMN, decision tables |
| [M6-mo-hinh-du-lieu](modules/M6-mo-hinh-du-lieu/README.md) | Data models: ERD, normalization, data dictionary, CRUD |
| [M7-uml](modules/M7-uml/README.md) | All 14 UML diagrams |
| [M8-kien-truc](modules/M8-kien-truc/README.md) | Architecture: styles, ADR, C4, deployment |
| [M9-tich-hop](modules/M9-tich-hop/README.md) | End-to-end analysis, traceability, consistency |

| Reference | Contents |
|---|---|
| [modules/README.md](modules/README.md) | How the course is organised and how to study it |
| [modules/roadmap.md](modules/roadmap.md) | Reading order, time needed, three study paces |
| [modules/glossary.md](modules/glossary.md) | English–Vietnamese terms, linked to the lessons |
| [modules/references.md](modules/references.md) | Books, papers and standards cited |
| [modules/case-study/bankassist.md](modules/case-study/bankassist.md) | BankAssist, the fictional bank assistant used in the examples |

## Repository layout

```
README.md, README-vi.md        this guide, in English and Vietnamese
modules/                       lessons M1–M9, roadmap, glossary, references, case study
plugins/system-analysis-design/
  skills/                      the six skills
  commands/                    the 40 commands
  shared/                      rules copied into the skills
  scripts/                     package checks and generators
plugins/codex/                 generated Codex version of the plugin
.claude-plugin/, .agents/, .cursor-plugin/   marketplace files
```

To change the skills, read the [package README](plugins/system-analysis-design/README.md) first: some files are generated or copied.
