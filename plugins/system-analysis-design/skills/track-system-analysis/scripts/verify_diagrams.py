"""Mechanical checks for an analysis set. Usage: verify_diagrams.py [analysis-folder]

Reads index.md and the chart files it lists. Reports errors and warnings; exits 1 on any error.
It checks structure and naming only, never the meaning of a chart.
Uses only the Python standard library.
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

STATUSES = {"planned", "drawn", "needs-update"}
FILE_NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*\.md$")
NO_MERMAID = {"decision-table", "data-dictionary", "crud-matrix", "timing-diagram", "adr", "rtm"}
# Applied to the text of one quoted node or edge label, so arrows and syntax are never read as names.
ID_NAME = re.compile(
    r"^((?:F|P|D)\d+(?:\.\d+)*|UC-\d+|EX-\d+|ST-\d+)(?:<br\s*/?>|\s)+([^\W\d_][^\n]*)$"
)
KEYWORDS = {"subgraph", "flowchart", "graph", "direction", "end", "class", "style", "classDef", "click", "title"}


def mermaid_blocks(text):
    return re.findall(r"^```mermaid\n(.*?)^```", text.replace("\r", ""), re.S | re.M)


def parse_table(text, required):
    """Return the rows of the first table whose header has all required columns."""
    lines = text.replace("\r", "").split("\n")
    for i, line in enumerate(lines):
        cells = [c.strip().lower() for c in line.strip().strip("|").split("|")]
        if line.strip().startswith("|") and all(r in cells for r in required):
            rows = []
            for row in lines[i + 2:]:
                if not row.strip().startswith("|"):
                    break
                values = [c.strip() for c in row.strip().strip("|").split("|")]
                rows.append(dict(zip(cells, values)))
            return rows
    return None


def count(kind, code):
    if kind == "dfd":
        return "processes", len(set(re.findall(r"\bP\d+(?:\.\d+)*\b", code))), 9
    if kind == "use-case-diagram":
        return "use cases", len(set(re.findall(r"\bUC-\d+\b", code))), 9
    if kind == "erd":
        names = set()
        for a, b in re.findall(r"^\s*(\w+)\s+\S+--\S+\s+(\w+)", code, re.M):
            names |= {a, b}
        return "entities", len(names), 9
    if kind == "sequence-diagram":
        return "participants", len(re.findall(r"^\s*(?:participant|actor)\s", code, re.M)), 7
    if kind == "state-machine-diagram":
        states = set()
        for a, b in re.findall(r"(\S+)\s*-->\s*(\S+)", code):
            states |= {a, b}
        return "states", len(states - {"[*]"}), 9
    if kind in {"bpmn", "swimlane"}:
        return "lanes", len(re.findall(r"^\s*subgraph\s", code, re.M)), 6
    if kind in {"fdd", "wbs", "flowchart", "activity-diagram", "hierarchy-chart"}:
        ids = set(re.findall(r"\b([A-Za-z_]\w*)\s*(?=\[\[|\[\(|\[|\(\(|\(|\{\{|\{)", code)) - KEYWORDS
        return "nodes", len(ids), 15
    if kind == "context-diagram":
        ids = set(re.findall(r"\b([A-Za-z_]\w*)\s*(?=\[\[|\[|\(\(|\()", code)) - KEYWORDS
        return "nodes", len(ids), 10
    return None


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else "docs/analysis")
    errors, warnings = [], []
    index = folder / "index.md"
    if not index.exists():
        print(f"ERROR no index.md in {folder}")
        return 1
    rows = parse_table(index.read_text("utf-8"), ["title", "type", "file", "parent", "status", "sources"])
    if rows is None:
        print("ERROR index.md has no Charts table with columns: Title, Type, File, Parent, Status, Sources")
        return 1

    titles = [r["title"] for r in rows]
    files = [r["file"] for r in rows]
    for dup in {t for t in titles if titles.count(t) > 1}:
        errors.append(f"duplicate title in index: {dup}")
    for dup in {f for f in files if files.count(f) > 1}:
        errors.append(f"duplicate file in index: {dup}")

    names = defaultdict(lambda: defaultdict(set))
    counts = defaultdict(int)
    listed = set()
    for r in rows:
        title, kind, file, parent, status = (r["title"], r["type"], r["file"], r["parent"], r["status"].lower())
        counts[status] += 1
        if status not in STATUSES:
            errors.append(f"{title}: status '{r['status']}' is not one of planned, drawn, needs-update")
        if parent not in {"-", "", "none"} and parent not in titles:
            errors.append(f"{title}: parent '{parent}' is not a chart in the index")
        if status == "planned":
            continue
        path = (folder / file).resolve()
        listed.add(path)
        if not FILE_NAME.match(Path(file).name):
            errors.append(f"{file}: file name must be lowercase ASCII words joined by hyphens, ending .md")
        if not path.exists():
            errors.append(f"{file}: listed as {status} but the file does not exist")
            continue
        text = path.read_text("utf-8")
        heading = next((ln[2:].strip() for ln in text.splitlines() if ln.startswith("# ")), "")
        if heading != title:
            errors.append(f"{file}: first heading '{heading}' differs from the index title '{title}'")
        blocks = mermaid_blocks(text)
        if kind not in NO_MERMAID and not blocks:
            warnings.append(f"{file}: no Mermaid block")
        for code in blocks:
            for label in re.findall(r'"([^"\n]*)"', code):
                match = ID_NAME.match(label.strip())
                if match:
                    ident, name = match.groups()
                    names[ident][re.sub(r"\s*\(shared\)\s*", "", name).strip().lower()].add(file)
            measured = count(kind, code)
            if measured and measured[1] > measured[2]:
                warnings.append(f"{file}: {measured[1]} {measured[0]} exceeds the usual limit of {measured[2]}; consider child charts")
        for src in re.split(r"[;,]", r["sources"]):
            src = src.strip().strip("`")
            if not src or re.fullmatch(r"[A-Z]+-?\d+(\.\d+)*", src):
                continue
            for base in (folder, folder.parent, folder.parent.parent):
                candidate = base / src
                if candidate.is_file():
                    if candidate.stat().st_mtime > path.stat().st_mtime and status == "drawn":
                        warnings.append(f"{file}: source {src} is newer than the chart; it may need an update")
                    break

    for ident, variants in sorted(names.items()):
        if len(variants) > 1:
            detail = "; ".join(f"'{v}' in {', '.join(sorted(f))}" for v, f in variants.items())
            errors.append(f"name drift for {ident}: {detail}")

    for path in sorted(folder.rglob("*.md")):
        if path.resolve() in listed or path.name == "index.md":
            continue
        if mermaid_blocks(path.read_text("utf-8")):
            warnings.append(f"{path.relative_to(folder).as_posix()}: has a Mermaid chart but is not in the index")

    for line in errors:
        print("ERROR", line)
    for line in warnings:
        print("WARN ", line)
    summary = ", ".join(f"{counts[s]} {s}" for s in ("planned", "drawn", "needs-update"))
    print(f"{len(rows)} charts: {summary}; {len(errors)} errors, {len(warnings)} warnings")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
