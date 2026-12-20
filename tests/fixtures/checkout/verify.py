#!/usr/bin/env python3
"""Verify fixture behavior offline without modifying fixture sources."""
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def run(*args, **kwargs):
    return subprocess.run(args, text=True, capture_output=True, **kwargs)


def main():
    with tempfile.TemporaryDirectory(prefix="checkout-fixture-") as temp:
        root = Path(temp).resolve() / "repos"
        subprocess.run([sys.executable, str(HERE / "create.py"), str(root)], check=True)
        for name in ("service", "rules"):
            repo = root / name
            top = run("git", "-C", str(repo), "rev-parse", "--show-toplevel", check=True)
            assert Path(top.stdout.strip()).resolve() == repo.resolve()
            assert not run("git", "-C", str(repo), "status", "--porcelain", check=True).stdout
        service = root / "service"
        result = run(sys.executable, "-B", "-m", "unittest", "-v", cwd=service)
        assert result.returncode != 0 and "test_discount_cannot_make_merchandise_negative" in result.stderr
        assert "-100 != 300" in result.stderr, result.stderr
        assert "FAILED (failures=1)" in result.stderr, result.stderr
        source = service / "checkout.py"
        source.write_text(source.read_text().replace("subtotal - discount + shipping", "max(0, subtotal - discount) + shipping"))
        result = run(sys.executable, "-B", "-m", "unittest", "-v", cwd=service)
        assert result.returncode == 0, result.stderr
        assert "Ran 4 tests" in result.stderr, result.stderr
        sys.path.insert(0, str(service))
        from checkout import total
        assert total(500, 900, 300) == 300 and total(500, 900, 300) != 0
        print("Verified: two clean repositories, expected regression, passing correction, contradictory requirement.")


if __name__ == "__main__":
    main()
