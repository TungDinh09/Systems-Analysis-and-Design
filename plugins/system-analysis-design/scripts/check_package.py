"""Check the package. With --sync, first copy the shared files into the skills and regenerate the commands and the Codex plugin.

Uses only the Python standard library.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_codex  # noqa: E402
import build_commands  # noqa: E402

MANIFESTS = ["plugin.json", ".claude-plugin/plugin.json", "gemini-extension.json"]
# shared file -> skills that need a private copy (None means every skill)
SYNC = {
    "core-rules.md": None,
    "naming-rules.md": {"gather-system-requirements", "decompose-system", "draw-system-diagram", "track-system-analysis", "choose-architecture"},
    "chart-rules.md": {"draw-system-diagram"},
    "index-rules.md": {"draw-system-diagram", "track-system-analysis"},
    "diagram-plan.md": {"gather-system-requirements", "decompose-system", "draw-system-diagram"},
}
# These files can load in every session, which would defeat on-demand rules.
ALWAYS_LOADED = ["GEMINI.md", "AGENTS.md", "CLAUDE.md"]


def main() -> int:
    errors = []
    sync = "--sync" in sys.argv
    if sync:
        build_commands.main()
    skills = sorted(p.parent for p in (ROOT / "skills").glob("*/SKILL.md"))
    if not skills:
        errors.append("no skills found")

    for skill in skills:
        for name, only in SYNC.items():
            if only is not None and skill.name not in only:
                continue
            source = ROOT / "shared" / name
            copy = skill / "references" / name
            if sync:
                copy.parent.mkdir(exist_ok=True)
                copy.write_bytes(source.read_bytes())
            if not copy.exists() or copy.read_text("utf-8") != source.read_text("utf-8"):
                errors.append(f"{skill.name}: {name} differs from the source; run with --sync")

        text = (skill / "SKILL.md").read_text("utf-8")
        front = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
        if not front:
            errors.append(f"{skill.name}: frontmatter must be one-line name, then description")
            continue
        name, description = front.groups()
        if name != skill.name or len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
            errors.append(f"{skill.name}: invalid name or folder mismatch: {name}")
        if len(description) > 1024 or ": " in description:
            errors.append(f"{skill.name}: description too long or contains ': ' (invalid YAML)")
        if len(text.splitlines()) > 500:
            errors.append(f"{skill.name}: SKILL.md exceeds 500 lines")

        linked = set(re.findall(r"\]\((references/[^)]+)\)", text))
        catalog = skill / "references" / "catalog.md"
        if catalog.exists():
            linked |= {f"references/{n}" for n in re.findall(r"\]\(([^)/]+\.md)\)", catalog.read_text("utf-8"))}
        present = {p.relative_to(skill).as_posix() for p in (skill / "references").glob("*.md")}
        for path in sorted(linked - present):
            errors.append(f"{skill.name}: missing {path}")
        for path in sorted(present - linked):
            errors.append(f"{skill.name}: {path} is never linked")

    if sync:
        build_codex.main()
    errors += build_codex.problems()

    refs = {p.name for p in (ROOT / "skills" / "draw-system-diagram" / "references").glob("*.md")}
    commands = {t[0] for t in build_commands.TYPES}
    for cmd, _title, ref, _fmt, _groups, _q in build_commands.TYPES:
        if ref not in refs:
            errors.append(f"type {cmd}: reference {ref} does not exist")
    plan = (ROOT / "shared" / "diagram-plan.md").read_text("utf-8")
    for cmd in re.findall(r"^\|.*\|\s*`([a-z0-9-]+)`\s*\|\s*$", plan, re.M):
        if cmd not in commands:
            errors.append(f"diagram-plan.md names an unknown type: {cmd}")

    errors += [f"{line}" for line in _generator_errors()]

    data = [json.loads((ROOT / m).read_text("utf-8")) for m in MANIFESTS]
    for field in ("name", "version", "description"):
        if len({d[field] for d in data}) != 1:
            errors.append(f"manifests disagree on {field}")
    if data[0]["name"] != ROOT.name:
        errors.append("manifest name differs from the folder name")
    errors += [f"{f} can load in every session" for f in ALWAYS_LOADED if (ROOT / f).exists()]

    print("\n".join(errors) or f"OK: {len(skills)} skills, {len(commands)} types, {len(MANIFESTS)} manifests")
    return int(bool(errors))


def _generator_errors():
    out = []
    files = build_commands.build()
    for rel, text in files.items():
        path = ROOT / rel
        if not path.exists() or path.read_text("utf-8") != text:
            out.append(f"generated file out of date: {rel}; run scripts/build_commands.py")
    for pattern in ("commands/*.md", "commands/*.toml"):
        for p in ROOT.glob(pattern):
            if p.relative_to(ROOT).as_posix() not in files:
                out.append(f"unexpected file: {p.relative_to(ROOT).as_posix()}")
    return out


if __name__ == "__main__":
    sys.exit(main())
