"""Route changes without excluding the required status from documentation PRs."""
import os
from pathlib import Path
import re
import subprocess

env = os.environ
if env.get("GITHUB_EVENT_NAME") == "pull_request":
    types = r"(feat|fix|docs|test|ci|build|refactor|perf|chore|revert|style)"
    if not re.fullmatch(types + r"/[a-z0-9]+(?:-[a-z0-9]+)*", env["BRANCH"]) and not env["BRANCH"].startswith("dependabot/"):
        raise SystemExit("Use a type/description branch")
    subject = re.compile(types + r"\([a-z0-9][a-z0-9._/-]*\): \S.*")
    commits = subprocess.check_output(
        ["git", "log", "--no-merges", "--format=%s", env["BASE"] + ".." + env["PR_HEAD"]],
        text=True,
    ).splitlines()
    if not all(subject.fullmatch(title) for title in [env["TITLE"], *commits]):
        raise SystemExit("Use type(scope): subject for commits and the PR title")

base = env.get("BASE")
full = ship = not base or base == "0" * 40
if not full:
    paths = subprocess.check_output(["git", "diff", "--no-renames", "--name-only", "-z", base, "HEAD"]).decode().split("\0")
    for name in filter(None, paths):
        if name.startswith(("docs/", ".github/ISSUE_TEMPLATE/")) or name in {
            "README.md", "AGENTS.md", "CONTRIBUTING.md", "SECURITY.md", "LICENSE", "NOTICE.md", "CHANGELOG.md",
            "tests/README.md", "tests/fixtures/checkout/README.md",
        }:
            continue
        full = True
        if name.startswith(("bots/", "cmd/", "sandbox/environments/", "scripts/", "skills/", "site/")) or name in {"go.mod", "go.sum"}:
            ship = True

if ship and base and env.get("GITHUB_EVENT_NAME") == "pull_request" and "CHANGELOG.md" not in paths:
    raise SystemExit("Add a user-facing CHANGELOG.md entry for this release")

with Path(env["GITHUB_OUTPUT"]).open("a") as out:
    print(f"full={str(full).lower()}", file=out)
    print(f"ship={str(ship).lower()}", file=out)
