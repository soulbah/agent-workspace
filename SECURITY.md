# Security policy

Report vulnerabilities in the current release or default branch through [GitHub private reporting](https://github.com/soulbah/agent-workspace/security/advisories/new). If the form is unavailable, contact the repository owner privately. Keep sensitive details out of issues, PRs and workflow logs.

Include the version, affected trust boundary, expected and observed behavior, impact and a minimal synthetic reproduction. Remove tokens, real targets, account paths and customer data.

## Verify a release

Choose the asset for your OS and CPU from [Releases](https://github.com/soulbah/agent-workspace/releases). Download it together with `SHA256SUMS`. Compare its SHA-256 with the corresponding entry and verify the attestation with GitHub CLI before execution. For example, on Linux AMD64, run the following in a new download directory.

```sh
asset=agent-workspace-linux-amd64
grep "  $asset$" SHA256SUMS | sha256sum --check - &&
gh attestation verify "$asset" --repo soulbah/agent-workspace &&
chmod 700 "$asset" &&
"./$asset" agent-workspace
```

The installer requires Git and creates a new checkout at the release SHA. It never sets up a bot, installs a plugin or authorizes a sandbox. Review [the plugin plan](docs/setup.md#authorize-the-base-configuration) separately. Each bot follows its linked checkout, so changes there affect future runs.

See [MCP access](docs/security.md) for gateway isolation, denial tests and cleanup.
