"""Check repository references, skill identity and shell examples without Orca or SBX."""

from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[2]
for folder in ("bots", "skills", "docs", "orca", "sandbox", "tests", "config"):
    for path in (root / folder).rglob("*.md"):
        text = path.read_text()
        if path.name == "SKILL.md":
            header = text.split("---", 2)[1]
            assert f"name: {path.parent.name}\n" in header, path
            assert re.search(r"^description: \S", header, re.M), path
        for link in re.findall(r"\]\(([^)]+)\)", text):
            if "://" not in link:
                assert (path.parent / link.split("#")[0]).exists(), (path, link)
        for example in re.findall(r"```(?:bash|sh)\n(.*?)```", text, re.S):
            subprocess.run(["bash", "-n"], input=example, text=True, check=True)

for role in (root / "bots").glob("*/SOUL.md"):
    assert "mission-delivery" in role.read_text(), role
print("References, skill identities and shell examples verified.")
