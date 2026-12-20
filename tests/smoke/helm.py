#!/usr/bin/env python3
"""Test real Douve and Helm Diff over stdio with a disposable SBX export double."""

import json
import os
import pathlib
import select
import subprocess
import sys
import tempfile
import tarfile

root = pathlib.Path(__file__).resolve().parent


def session(command, actions):
    p = subprocess.Popen(
        command,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=None,
        text=True,
        bufsize=1,
    )

    def send(obj):
        p.stdin.write(json.dumps(obj) + "\n")
        p.stdin.flush()

    def call(i, method, params):
        send({"jsonrpc": "2.0", "id": i, "method": method, "params": params})
        while True:
            if not select.select([p.stdout], [], [], 30)[0]:
                raise RuntimeError("MCP timeout")
            line = p.stdout.readline()
            if not line:
                raise RuntimeError("MCP process stopped")
            response = json.loads(line)
            if response.get("id") == i:
                return response

    try:
        init = call(
            1,
            "initialize",
            {
                "protocolVersion": "2025-03-26",
                "capabilities": {},
                "clientInfo": {"name": "synthetic-test", "version": "1"},
            },
        )
        assert "result" in init, init
        send({"jsonrpc": "2.0", "method": "notifications/initialized"})
        actions(call)
    finally:
        p.terminate()
        try:
            p.wait(timeout=5)
        except subprocess.TimeoutExpired:
            p.kill()
            p.wait()


def check_helm(call):
    tools = call(2, "tools/list", {})
    assert [x["name"] for x in tools["result"]["tools"]] == ["helm_diff"], tools
    forbidden = [
        {"target": "other"},
        {"target": "synthetic", "source": "git"},
        {"target": "synthetic", "source": "local"},
    ]
    for i, arguments in enumerate(forbidden, 3):
        reply = call(i, "tools/call", {"name": "helm_diff", "arguments": arguments})
        denied = reply["result"]
        assert denied["isError"] is True, reply
        assert (
            denied["content"][0]["text"] == "The requested tool call was not permitted."
        ), reply
    ok = call(
        6, "tools/call", {"name": "helm_diff", "arguments": {"target": "synthetic"}}
    )
    assert "result" in ok and not ok["result"].get("isError"), ok
    content = ok["result"]["content"]
    assert len(content) == 1 and content[0]["type"] == "text", ok
    assert (
        "-   value: baseline" in content[0]["text"]
        and "+   value: chart" in content[0]["text"]
    ), ok
    assert ok["result"]["structuredContent"]["changed"] is True, ok
    print("Helm policy: target allowed, other target and extra argument denied")


if len(sys.argv) != 3:
    sys.exit("Usage: helm.py DOUVE HELM_DIFF")
douve, helm = map(os.path.abspath, sys.argv[1:])
with tempfile.TemporaryDirectory(prefix="mcp-synthetic-") as tmp:
    t = pathlib.Path(tmp)
    subprocess.run([sys.executable, root / "charts.py"], cwd=t, check=True)
    for name in ("baseline", "chart"):
        with tarfile.open(
            t / (name + ".tar"), "w", format=tarfile.USTAR_FORMAT
        ) as archive:
            archive.add(t / name, arcname=name)
    fake = t / "sbx"
    fake.write_text("""#!/bin/sh
case "$*" in
  *"-- baseline") exec /bin/cat "$(dirname "$0")/baseline.tar" ;;
  *"-- chart") exec /bin/cat "$(dirname "$0")/chart.tar" ;;
  *) exit 1 ;;
esac
""")
    fake.chmod(0o700)
    config = t / "helm.yaml"
    config.write_text(
        "targets:\n  synthetic:\n    docker_sandbox:\n      name: synthetic-sandbox\n      binary: "
        + str(fake)
        + "\n      home: "
        + tmp
        + "\n    baseline: /workspace/baseline\n    chart: /workspace/chart\n"
    )
    session(
        [
            douve,
            "--config",
            str(root.parents[1] / "config/mcp/douve-helm.yaml"),
            "--",
            helm,
            "-config",
            str(config),
        ],
        check_helm,
    )
