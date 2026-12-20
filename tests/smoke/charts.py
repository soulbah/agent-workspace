"""Create two disposable charts in an empty Mission directory."""

from pathlib import Path

for name in ("baseline", "chart"):
    root = Path(name)
    root.mkdir()
    (root / "templates").mkdir()
    (root / "Chart.yaml").write_text("apiVersion: v2\nname: demo\nversion: 0.1.0\n")
    (root / "templates/config.yaml").write_text(
        "apiVersion: v1\nkind: ConfigMap\nmetadata:\n  name: example\ndata:\n  value: "
        + name
        + "\n"
    )
