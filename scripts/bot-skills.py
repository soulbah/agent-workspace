"""Check one bot's skill links or add missing links without replacing existing files."""

import argparse
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("home", type=Path)
parser.add_argument("--link", action="store_true", help="create missing links")
args = parser.parse_args()
home = args.home.resolve(strict=True)
name = json.loads((home / "bot.json").read_text())["name"]
roles = {p.read_text().splitlines()[0][2:]: p.parent.name for p in (root / "bots").glob("*/SOUL.md")}
if name not in roles:
    parser.error("Unknown bot name")
selected = ["mission-delivery", "evidence-review"]
for row in (root / "skills/roles.txt").read_text().splitlines():
    skill, *owners = row.split()
    if roles[name] in owners:
        if Path(skill).name != skill or skill in (".", ".."):
            parser.error("Invalid skill name")
        selected.append(skill)
directory = home / "skills"
if directory.is_symlink() or not directory.is_dir():
    parser.error("Expected a native bot skills directory")
links = {home / "workspace-source": root}
for skill in selected:
    source = root / "skills" / skill
    if not (source / "SKILL.md").is_file():
        parser.error(f"Missing skill {skill}")
    links[directory / skill] = source

missing = []
for link, target in links.items():
    if link.resolve() == target:
        continue
    if link.exists() or link.is_symlink():
        parser.error(f"Conflicting path: {link}")
    missing.append(link)
if missing and not args.link:
    parser.error(f"Missing link: {missing[0]}")
for link in missing:
    link.symlink_to(links[link], target_is_directory=True)
print(name, "verified", len(links) - 1, "skills")
