# Third-party notices

The native installers use the Go standard library with no third-party Go modules. The [Go license](LICENSES/Go.txt) accompanies the project license in the release asset `LICENSES.txt`.

Git, Python, Orca, Docker Sandboxes and [Docker Sandbox Workspaces](https://github.com/soulbah/sbx-orca) are separate installations. The profiles reference Task, Trivy and Vale kits by digest. Docker resolves the selected kits during provisioning. The distribution contains no kit images, plugin code or agent credentials.

[Douve](https://github.com/soulbah/douve) and [Helm Diff MCP](https://github.com/soulbah/helm-diff-mcp) provide optional host integrations. Their executables and configurations remain separate. GitHub Actions run in CI and are pinned to full commit IDs.
