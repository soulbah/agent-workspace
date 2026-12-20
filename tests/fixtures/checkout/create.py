#!/usr/bin/env python3
"""Create two isolated synthetic Git repositories in an empty directory."""
import argparse
from pathlib import Path
import shutil
import subprocess

HERE = Path(__file__).resolve().parent


def git(repo, *args):
    subprocess.run(["git", "-C", str(repo), *args], check=True,
                   stdout=subprocess.DEVNULL)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="new or empty directory")
    args = parser.parse_args()
    root = args.destination.resolve()
    if root.exists() and (not root.is_dir() or any(root.iterdir())):
        parser.error("destination must be a new or empty directory")
    root.mkdir(parents=True, exist_ok=True)
    for name in ("service", "rules"):
        repo = root / name
        shutil.copytree(HERE / name, repo, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        git(repo, "init", "-q")
        git(repo, "config", "user.name", "Synthetic Fixture")
        git(repo, "config", "user.email", "fixture@example.invalid")
        git(repo, "add", ".")
        git(repo, "-c", "commit.gpgsign=false", "commit", "-qm", "Initial synthetic checkout")
    print(root)


if __name__ == "__main__":
    main()
