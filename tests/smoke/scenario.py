#!/usr/bin/env python3
"""Exercise two local Git repositories and a synthetic CI check."""

from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


def run(*args, cwd, env=None, expect=0):
    result = subprocess.run(args, cwd=cwd, env=env, text=True, capture_output=True)
    if result.returncode != expect:
        raise RuntimeError(
            f"{args}: exit code {result.returncode}, expected {expect}\n{result.stdout}{result.stderr}"
        )
    return result


def git(repo, *args):
    return run("git", *args, cwd=repo).stdout.strip()


def init_repo(root, name):
    repo = root / name
    shutil.copytree(FIXTURES / name, repo)
    git(repo, "init", "-q")
    git(repo, "config", "user.name", "Smoke Test")
    git(repo, "config", "user.email", "smoke@example.invalid")
    git(repo, "add", ".")
    git(repo, "commit", "-qm", "Initial synthetic fixture")
    return repo


def work(root, name):
    """Work on one independent clone."""
    clone = root / (name + "-work")
    run("git", "clone", "-q", str(root / name), str(clone), cwd=root)
    git(clone, "config", "user.name", "Smoke Test")
    git(clone, "config", "user.email", "smoke@example.invalid")
    git(clone, "checkout", "-qb", "mission/synthetic")
    path = clone / ("service.json" if name == "service" else "policy.json")
    data = json.loads(path.read_text())
    if name == "service":
        data.update(healthcheck=True, timeout_seconds=45)
    else:
        data["max_timeout_seconds"] = 40
    path.write_text(json.dumps(data) + "\n")
    git(clone, "add", path.name)
    git(clone, "commit", "-qm", "Synthetic independent change")
    return clone


def ci(service, policy, expected):
    env = os.environ.copy()
    env["POLICY_REPO"] = str(policy)
    result = run(sys.executable, "check.py", cwd=service, env=env, expect=expected)
    print(result.stderr.strip(), flush=True)
    return result


def main():
    with tempfile.TemporaryDirectory(prefix="agent-workspace-smoke-") as tmp:
        root = Path(tmp)
        for name in ("service", "policy"):
            init_repo(root, name)
        print("Two disposable Git repositories ready.", flush=True)
        with ThreadPoolExecutor(max_workers=2) as pool:
            service_future = pool.submit(work, root, "service")
            policy_future = pool.submit(work, root, "policy")
            service, policy = service_future.result(), policy_future.result()
        print("Both branches ready. Running dependent checks.", flush=True)
        failed = ci(service, policy, 1)
        if (
            "test_timeout_matches_policy" not in failed.stderr
            or "45 not less than or equal to 40" not in failed.stderr
        ):
            raise RuntimeError("Unexpected CI failure.")
        print("Expected failure confirmed. Correcting service.", flush=True)
        path = service / "service.json"
        data = json.loads(path.read_text())
        data["timeout_seconds"] = 40
        path.write_text(json.dumps(data) + "\n")
        git(service, "add", "service.json")
        git(service, "commit", "-qm", "Fix timeout to satisfy policy")
        ci(service, policy, 0)
        assert len(git(service, "rev-list", "--all").splitlines()) == 3
        assert len(git(policy, "rev-list", "--all").splitlines()) == 2
        for repo in (service, policy):
            if git(repo, "status", "--porcelain"):
                raise RuntimeError(f"Dirty worktree: {repo.name}")
        print("Fix, histories and worktrees verified.", flush=True)


if __name__ == "__main__":
    main()
