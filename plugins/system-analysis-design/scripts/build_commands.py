"""Generate the slash commands, the Gemini commands, the diagram catalog and COMMANDS.md.

The registry below is the single source of truth for diagram types and groups.
Run with --check to compare the generated files with what is on disk.
Uses only the Python standard library.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DRAW = "draw-system-diagram"
TRACK = "track-system-analysis"

# (command, title, reference file, format, groups, question)
TYPES = [
    ("mind-map", "Mind map", "mind-map.md", "mermaid", ["decomposition-charts"], "What do we know and not know yet? (brainstorming aid)"),
    ("context-diagram", "Context diagram", "context.md", "mermaid", ["decomposition-charts"], "Who and what does the system exchange data with?"),
    ("fdd", "Function decomposition diagram (FDD)", "fdd.md", "mermaid", ["decomposition-charts"], "What functions does the system consist of?"),
    ("hierarchy-chart", "Hierarchy and structure chart", "hierarchy-chart.md", "mermaid", ["decomposition-charts"], "Which program module calls which? (design)"),
    ("wbs", "Work breakdown structure (WBS)", "wbs.md", "mermaid", ["decomposition-charts"], "What must the project deliver? (project work, not system structure)"),
    ("flowchart", "Flowchart", "flowchart.md", "mermaid", ["process-models"], "In what order do the steps and decisions of one procedure run?"),
    ("dfd", "Data flow diagram (DFD)", "dfd.md", "mermaid", ["process-models"], "How does data move, and where is it stored?"),
    ("bpmn", "BPMN process model", "bpmn-swimlane.md", "mermaid", ["process-models"], "Who does which step, with events, messages and exceptions?"),
    ("swimlane", "Swimlane diagram", "bpmn-swimlane.md", "mermaid", ["process-models"], "Who does which step in a flow between roles?"),
    ("decision-tree", "Decision tree", "decision-tree.md", "mermaid", ["process-models"], "Which chain of conditions leads to which action?"),
    ("decision-table", "Decision table", "decision-table.md", "table", ["process-models"], "Which combination of conditions leads to which action?"),
    ("erd", "Entity relationship diagram (ERD)", "erd.md", "mermaid", ["data-models"], "What information is kept, and how is it related?"),
    ("data-dictionary", "Data dictionary", "data-dictionary.md", "table", ["data-models"], "What does each data item mean?"),
    ("crud-matrix", "CRUD matrix", "crud-matrix.md", "table", ["data-models"], "Which process creates, reads, updates or deletes which data?"),
    ("class-diagram", "UML class diagram", "class-diagram.md", "mermaid", ["uml"], "What is the static structure of the concepts or classes?"),
    ("object-diagram", "UML object diagram", "object-diagram.md", "mermaid", ["uml"], "What do real instances look like at one moment?"),
    ("component-diagram", "UML component diagram", "component-diagram.md", "mermaid", ["uml"], "Which replaceable modules exist and which interfaces connect them?"),
    ("package-diagram", "UML package diagram", "package-diagram.md", "mermaid", ["uml"], "How are elements grouped, and what depends on what?"),
    ("deployment-diagram", "UML deployment diagram", "deployment-diagram.md", "mermaid", ["uml", "c4"], "Where does it run, in which network zone, over which protocol?"),
    ("composite-structure-diagram", "UML composite structure diagram", "composite-structure-diagram.md", "mermaid", ["uml"], "How do the parts inside one component collaborate?"),
    ("profile-diagram", "UML profile diagram", "profile-diagram.md", "mermaid", ["uml"], "Which custom stereotypes extend UML here?"),
    ("use-case-diagram", "UML use case diagram", "use-case.md", "mermaid", ["uml"], "What goals can each user achieve?"),
    ("activity-diagram", "UML activity diagram", "activity-diagram.md", "mermaid", ["uml"], "What is the control and object flow, including parallel work?"),
    ("state-machine-diagram", "UML state machine diagram", "state-machine.md", "mermaid", ["uml"], "What conditions does one object pass through?"),
    ("sequence-diagram", "UML sequence diagram", "sequence.md", "mermaid", ["uml"], "Which parts call each other, in what order, in one scenario?"),
    ("communication-diagram", "UML communication diagram", "communication-diagram.md", "mermaid", ["uml"], "Which participants are linked in one collaboration?"),
    ("interaction-overview-diagram", "UML interaction overview diagram", "interaction-overview-diagram.md", "mermaid", ["uml"], "How do several interactions combine into one flow?"),
    ("timing-diagram", "UML timing diagram", "timing-diagram.md", "table", ["uml"], "How do states change against tight time limits? (table; no Mermaid notation)"),
    ("c4-context", "C4 system context", "c4-context.md", "mermaid", ["c4"], "Who uses the system and which systems does it depend on?"),
    ("c4-container", "C4 container diagram", "c4-container.md", "mermaid", ["c4"], "Which units run or store data, and how do they talk?"),
    ("c4-component", "C4 component diagram", "c4-component.md", "mermaid", ["c4"], "What is inside one complex container?"),
    ("adr", "Architecture decision record (ADR)", "adr.md", "document", ["c4"], "Why was this design chosen over the alternatives?"),
    ("rtm", "Requirements traceability matrix (RTM)", "rtm.md", "table", [], "Is every requirement built and tested, and why does each product exist?"),
]

GROUPS = [
    ("uml", "UML", "the UML diagrams that the sources justify"),
    ("c4", "C4 and architecture", "the C4 views, deployment and ADRs that the sources justify"),
    ("process-models", "process models", "the process and decision models that the sources justify"),
    ("data-models", "data models", "the data models that the sources justify"),
    ("decomposition-charts", "decomposition charts", "the context, function and structure charts that the sources justify"),
]

HINT = '"[source file or folder | description | scope such as P5]"'


def command_md(name, description, body):
    return (
        "---\n"
        f"description: {description}\n"
        f"argument-hint: {HINT}\n"
        "disable-model-invocation: true\n"
        "---\n"
        f"{body}\n"
    )


def command_toml(description, body):
    return f'description = "{description}"\nprompt = """\n{body}\n"""\n'


def build():
    """Return {relative path: text} for every generated file."""
    out = {}

    def add(name, description, md_body, toml_body):
        out[f"commands/{name}.md"] = command_md(name, description, md_body)
        out[f"commands/{name}.toml"] = command_toml(description, toml_body)

    for cmd, title, ref, fmt, _groups, question in TYPES:
        desc = f"Draw a {title} with the package rules and track it in the analysis index"
        if fmt == "table":
            desc = desc.replace("Draw a", "Write a")
        md = (
            f"Use the `{DRAW}` skill in **single mode** for the type `{cmd}` (reference `references/{ref}`).\n\n"
            "Input: $ARGUMENTS\n\n"
            "If the input is empty, look for sources in the project (`docs/analysis/index.md` first), then ask what to draw."
        )
        toml = (
            f"Activate the `{DRAW}` skill and follow it in single mode for the type `{cmd}` (reference `references/{ref}`).\n\n"
            "User input: {{args}}\n\n"
            "If the input is empty, look for sources in the project (`docs/analysis/index.md` first), then ask what to draw."
        )
        add(cmd, desc, md, toml)

    for name, label, summary in GROUPS:
        members = [t[0] for t in TYPES if name in t[4]]
        desc = f"Plan, confirm and draw {summary}"
        md = (
            f"Use the `{DRAW}` skill in **group mode** for the group `{name}` ({', '.join(members)}).\n\n"
            "Input: $ARGUMENTS\n\n"
            "If the input starts with one of those type names, draw only that type. Otherwise propose which of them the sources justify, and wait for confirmation before drawing."
        )
        toml = (
            f"Activate the `{DRAW}` skill and follow it in group mode for the group `{name}` ({', '.join(members)}).\n\n"
            "User input: {{args}}\n\n"
            "If the input starts with one of those type names, draw only that type. Otherwise propose which of them the sources justify, and wait for confirmation before drawing."
        )
        add(name, desc, md, toml)

    add(
        "diagram-plan",
        "Propose the minimum set of diagrams the sources justify, without drawing them",
        f"Use the `{DRAW}` skill in **plan mode**.\n\nInput: $ARGUMENTS\n\nPropose the plan and wait for confirmation. Do not draw anything yet.",
        f"Activate the `{DRAW}` skill and follow it in plan mode.\n\nUser input: {{{{args}}}}\n\nPropose the plan and wait for confirmation. Do not draw anything yet.",
    )
    add(
        "analysis-status",
        "Report and verify the analysis set, showing planned, drawn and stale charts and any inconsistency",
        f"Use the `{TRACK}` skill.\n\nInput: $ARGUMENTS",
        f"Activate the `{TRACK}` skill and follow it.\n\nUser input: {{{{args}}}}",
    )

    lines = [
        "# Diagram catalog",
        "",
        "Generated by `scripts/build_commands.py`. Do not edit by hand.",
        "",
        "Read only the reference for the chosen type.",
        "",
        "| Type | Format | Reference |",
        "|---|---|---|",
    ]
    for cmd, title, ref, fmt, _g, question in TYPES:
        lines.append(f"| `{cmd}` | {fmt} | [{ref}]({ref}) |")
    lines += ["", "## Groups", "", "| Group | Types |", "|---|---|"]
    for name, _label, _summary in GROUPS:
        lines.append(f"| `{name}` | {', '.join('`' + t[0] + '`' for t in TYPES if name in t[4])} |")
    lines += [
        "",
        "## Notes",
        "",
        "- `mermaid`: drawn in Mermaid. DFD, BPMN, use case, activity, component, package, deployment, composite structure, communication, interaction overview and profile are approximations built on `flowchart` or `classDiagram`. Say so when the formal notation matters.",
        "- `table`: delivered as a Markdown table. `timing-diagram` has no Mermaid notation.",
        "- `document`: delivered as a Markdown document.",
        "- `bpmn` and `swimlane` share one reference.",
        "- C4 diagrams use Mermaid's experimental C4 syntax.",
        "",
    ]
    out[f"skills/{DRAW}/references/catalog.md"] = "\n".join(lines)

    cmds = ["# Commands", "", "Generated by `scripts/build_commands.py`. Do not edit by hand.", ""]
    cmds += [
        "| Command | Does |",
        "|---|---|",
        "| `diagram-plan` | Propose the minimum set of diagrams from your sources; draws nothing |",
        "| `analysis-status` | Report planned, drawn and stale charts, and check consistency |",
    ]
    for name, label, summary in GROUPS:
        cmds.append(f"| `{name}` | Plan, confirm and draw {summary}; or draw one type if you name it |")
    for cmd, title, _r, _f, _g, question in TYPES:
        cmds.append(f"| `{cmd}` | {title}: {question} |")
    cmds += [
        "",
        "## How to call them",
        "",
        "| Tool | Form | Example |",
        "|---|---|---|",
        "| Claude Code | `/system-analysis-design:<command>` | `/system-analysis-design:dfd docs/requirements.md` |",
        "| Gemini CLI | `/<command>` | `/dfd docs/requirements.md` |",
        "| Codex | `$system-analysis-design:<command> <input>` | `$system-analysis-design:dfd docs/requirements.md` |",
        f"| Cursor | `/{DRAW} <command> <input>` | `/{DRAW} dfd docs/requirements.md` |",
        "",
        "The skills (" + ", ".join(f"`{p.parent.name}`" for p in sorted((ROOT / "skills").glob("*/SKILL.md")))
        + ") can also be called by name or by describing the task.",
        "",
    ]
    out["COMMANDS.md"] = "\n".join(cmds)
    return out


def main():
    files = build()
    check = "--check" in sys.argv
    bad = []
    for rel, text in files.items():
        path = ROOT / rel
        if check:
            if not path.exists() or path.read_text("utf-8") != text:
                bad.append(rel)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, "utf-8", newline="\n")
    if check:
        stale = sorted(
            p.relative_to(ROOT).as_posix()
            for pattern in ("commands/*.md", "commands/*.toml")
            for p in ROOT.glob(pattern)
            if p.relative_to(ROOT).as_posix() not in files
        )
        for rel in bad:
            print(f"generated file out of date: {rel}; run scripts/build_commands.py")
        for rel in stale:
            print(f"unexpected file: {rel}")
        return int(bool(bad or stale))
    print(f"wrote {len(files)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
