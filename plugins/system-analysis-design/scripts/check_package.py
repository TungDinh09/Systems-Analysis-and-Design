"""Check the package. With --sync, first copy shared/core-rules.md into every skill.

Uses only the Python standard library.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "shared" / "core-rules.md"
MANIFESTS = ["plugin.json", ".claude-plugin/plugin.json", "gemini-extension.json"]
# These files can load in every session, which would defeat on-demand rules.
ALWAYS_LOADED = ["GEMINI.md", "AGENTS.md", "CLAUDE.md"]


def main() -> int:
    errors = []
    skills = sorted(p.parent for p in (ROOT / "skills").glob("*/SKILL.md"))
    if not skills:
        errors.append("no skills found")

    for skill in skills:
        copy = skill / "references" / "core-rules.md"
        if "--sync" in sys.argv:
            copy.parent.mkdir(exist_ok=True)
            copy.write_bytes(SOURCE.read_bytes())
        if not copy.exists() or copy.read_text("utf-8") != SOURCE.read_text("utf-8"):
            errors.append(f"{skill.name}: core rules differ from the source; run with --sync")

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
        present = {p.relative_to(skill).as_posix() for p in (skill / "references").glob("*.md")}
        for path in sorted(linked - present):
            errors.append(f"{skill.name}: missing {path}")
        for path in sorted(present - linked):
            errors.append(f"{skill.name}: {path} is never linked from SKILL.md")

    data = [json.loads((ROOT / m).read_text("utf-8")) for m in MANIFESTS]
    for field in ("name", "version", "description"):
        if len({d[field] for d in data}) != 1:
            errors.append(f"manifests disagree on {field}")
    if data[0]["name"] != ROOT.name:
        errors.append("manifest name differs from the folder name")
    errors += [f"{f} can load in every session" for f in ALWAYS_LOADED if (ROOT / f).exists()]

    print("\n".join(errors) or f"OK: {len(skills)} skills, {len(MANIFESTS)} manifests")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
