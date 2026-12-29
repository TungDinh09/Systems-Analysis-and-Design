"""Generate the Codex plugin in plugins/codex/system-analysis-design.

Codex does not read commands/, so there each command becomes a small skill.
The six skills are copied unchanged. Run after the shared files are synced.
Run with --check to compare the generated files with what is on disk.
Uses only the Python standard library.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_commands import DRAW, GROUPS, ROOT, TRACK, TYPES  # noqa: E402

OUT = ROOT.parent / "codex" / ROOT.name
IGNORED = {"__pycache__"}


def wrapper(name, description, target, body):
    return (
        "---\n"
        f"name: {name}\n"
        f"description: {json.dumps(description, ensure_ascii=False)}\n"
        "---\n\n"
        f"Read [{target}](../{target}/SKILL.md) in full and follow it. "
        "Resolve every `references/` and `scripts/` path from that skill's folder, not from this one.\n\n"
        f"{body}\n\n"
        "Input: the rest of the user's request (a source file or folder, a description, or a scope such as P5).\n"
    )


def files_under(folder):
    return [p for p in sorted(folder.rglob("*")) if p.is_file() and not IGNORED & set(p.parts)]


def build():
    """Return {path relative to OUT: text} for every generated file."""
    out = {"plugin.json": (ROOT / "plugin.json").read_text("utf-8")}
    for path in files_under(ROOT / "skills"):
        out[path.relative_to(ROOT).as_posix()] = path.read_text("utf-8")

    def add(name, description, target, body):
        key = f"skills/{name}/SKILL.md"
        if key in out:
            raise ValueError(f"command and skill share the name {name}")
        out[key] = wrapper(name, description, target, body)

    for cmd, title, ref, fmt, _groups, question in TYPES:
        verb = "Draw" if fmt == "mermaid" else "Write"
        add(
            cmd,
            f"{verb} one chart or document of type {title}. {question}",
            DRAW,
            f"Use **single mode** for the type `{cmd}` (reference `references/{ref}`).\n\n"
            "If the input is empty, look for sources in the project (`docs/analysis/index.md` first), then ask what to draw.",
        )
    for name, _label, summary in GROUPS:
        members = ", ".join(t[0] for t in TYPES if name in t[4])
        add(
            name,
            f"Plan, confirm and draw {summary}.",
            DRAW,
            f"Use **group mode** for the group `{name}` ({members}).\n\n"
            "If the input starts with one of those type names, draw only that type. Otherwise propose which of them "
            "the sources justify, and wait for confirmation before drawing.",
        )
    add(
        "diagram-plan",
        "Propose the minimum set of diagrams the sources justify, without drawing them.",
        DRAW,
        "Use **plan mode**. Propose the plan and wait for confirmation. Do not draw anything yet.",
    )
    add(
        "analysis-status",
        "Report and verify the analysis set, showing planned, drawn and stale charts and any inconsistency.",
        TRACK,
        "Run its full check.",
    )
    return out


def problems():
    files = build()
    out = []
    for rel, text in files.items():
        path = OUT / rel
        if not path.exists() or path.read_text("utf-8") != text:
            out.append(f"Codex file out of date: {rel}; run scripts/check_package.py --sync")
    for path in files_under(OUT):
        rel = path.relative_to(OUT).as_posix()
        if rel not in files:
            out.append(f"unexpected Codex file: {rel}; delete it")
    return out


def main():
    if "--check" in sys.argv:
        bad = problems()
        print("\n".join(bad) or "OK")
        return int(bool(bad))
    files = build()
    for rel, text in files.items():
        path = OUT / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, "utf-8", newline="\n")
    print(f"wrote {len(files)} Codex files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
