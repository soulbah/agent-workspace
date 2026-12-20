"""Generate CalVer and user-facing notes from the reviewed changelog."""
from datetime import datetime, timezone
from pathlib import Path
import os
import re
import subprocess


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


prefix = datetime.now(timezone.utc).strftime("v%Y.%m%d.")
tags = [t for t in git("tag", "--merged", "HEAD", "--sort=-version:refname").splitlines()
        if re.fullmatch(r"v\d{4}\.\d{4}\.[1-9]\d*", t)]
number = 1 + max((int(t.split(".")[-1]) for t in tags if t.startswith(prefix)), default=0)
tag = prefix + str(number)
repo = "https://github.com/" + os.environ["GITHUB_REPOSITORY"]
notes = Path("CHANGELOG.md").read_text().split("## ", 2)[1].split("\n", 1)[1].strip()
if not notes or (tags and git("show", tags[0] + ":CHANGELOG.md").split("## ", 2)[1].strip().split("\n", 1)[1].strip() == notes):
    raise SystemExit("Add a new user-facing entry to CHANGELOG.md")
link = f"{repo}/compare/{tags[0]}...{tag}" if tags else f"{repo}/commits/{tag}/"
Path(os.environ["RUNNER_TEMP"], "notes.md").write_text(f"{notes}\n\n[Full changelog]({link})\n")
print(tag)
