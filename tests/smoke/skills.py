"""Verify bot links and specialist selection fixtures without touching Orca or SBX."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[2]
library = root / "skills"
common = {"mission-delivery", "evidence-review"}
cases = json.loads((root / "tests/fixtures/skills.json").read_text())
roles = {p.parent.name: set() for p in root.glob("bots/*/SOUL.md")}
rows = [line.split() for line in (library / "roles.txt").read_text().splitlines()]
assert sorted(cases) == sorted(row[0] for row in rows)
for skill, primary, *others in rows:
    for role in [primary, *others]:
        roles[role].add(skill)
assert {name for name, assigned in roles.items() if not assigned} == {"platform-lead"}
assert set(cases) | common == {p.parent.name for p in library.glob("*/SKILL.md")}


def run(*cmd, stdin="", ok=True):
    result = subprocess.run(cmd, cwd=root, input=stdin, text=True, capture_output=True)
    assert (result.returncode == 0) == ok, (cmd, result.stderr)
    return result.stdout


with tempfile.TemporaryDirectory() as tmp:
    for role, skills in roles.items():
        home = Path(tmp) / role
        directory = home / "skills"
        directory.mkdir(parents=True)
        title = (root / "bots" / role / "SOUL.md").read_text().splitlines()[0][2:]
        (home / "bot.json").write_text(json.dumps({"name": title}))
        link = [sys.executable, "scripts/bot-skills.py", home]
        run(*link, ok=False)
        conflict = directory / "evidence-review"
        conflict.write_text("owner data")
        run(*link, "--link", ok=False)
        assert conflict.read_text() == "owner data" and not (home / "workspace-source").exists()
        conflict.unlink()
        run(*link, "--link")
        run(*link, "--link")
        run(*link)
        assert (home / "workspace-source").samefile(root)
        assert {p.name for p in directory.iterdir()} == common | set(skills)
        for p in directory.iterdir():
            assert p.samefile(library / p.name)

for case in cases.values():
    assert case["input"].strip() and case["expect"].strip()
    assert case["expect"] not in case["input"]
print(f"Verified {len(roles)} bot assignments and {len(cases)} specialist cases.")
