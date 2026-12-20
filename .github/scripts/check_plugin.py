"""Validate the 3DJ Claude plugin layout. Exits non-zero on any problem."""
import json
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parents[2]
errors = []

for rel in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", ".mcp.json"):
    path = root / rel
    if not path.exists():
        errors.append(f"{rel}: missing")
        continue
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"{rel}: invalid JSON ({exc})")
        continue
    if rel.endswith("plugin.json") and not data.get("name"):
        errors.append(f"{rel}: no name")
    if rel.endswith(".mcp.json") and not data.get("mcpServers"):
        errors.append(f"{rel}: no mcpServers")


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        return None
    fields = {}
    for line in match.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields


skills = sorted((root / "skills").glob("*/SKILL.md"))
agents = sorted((root / "agents").glob("*.md"))
if not skills:
    errors.append("skills/: no SKILL.md found")
for path in skills + agents:
    rel = path.relative_to(root)
    fields = frontmatter(path)
    if fields is None:
        errors.append(f"{rel}: no YAML frontmatter")
        continue
    for key in ("name", "description"):
        if not fields.get(key):
            errors.append(f"{rel}: frontmatter has no {key}")
    if path.name == "SKILL.md" and fields.get("name") and fields["name"] != path.parent.name:
        errors.append(f"{rel}: name '{fields['name']}' does not match folder '{path.parent.name}'")

# Relative links inside skills must point at files that exist.
for path in skills:
    for target in re.findall(r"\]\((?!https?://|#|mailto:)([^)\s]+)\)", path.read_text(encoding="utf-8")):
        if not (path.parent / target.split("#")[0]).exists():
            errors.append(f"{path.relative_to(root)}: broken link {target}")

print(f"checked {len(skills)} skills, {len(agents)} agents")
for err in errors:
    print(f"::error::{err}")
sys.exit(1 if errors else 0)
