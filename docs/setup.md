# Set up your first bot

Start with Platform Lead for cross-repository work or [choose a specialist](../orca/README.md). Local questions need Orca, a signed-in agent and the bot's assigned skills. Add SBX for isolated execution.

## Install a release

Use Git for the [default branch](../README.md#try-it-locally). To install a published release on Linux or macOS, download the GitHub Pages script in an empty directory and inspect it before running it.

```sh
curl -fsSLO https://soulbah.github.io/agent-workspace/install.sh
cat install.sh
```

```sh
sh install.sh agent-workspace
cd agent-workspace
```

The script selects AMD64 or ARM64, checks the binary against the published SHA-256 manifest and starts the installer. Git checks out the exact release commit in a new directory. Existing directories stay untouched. To verify the build independently, use [GitHub attestations](../SECURITY.md#verify-a-release) before running the binary.

On Windows, download the matching executable and `SHA256SUMS` from [Releases](https://github.com/soulbah/agent-workspace/releases). Compare the digest before running the installer. For AMD64 in PowerShell, use the following commands.

```powershell
$asset = 'agent-workspace-windows-amd64.exe'
$entry = Select-String -Path .\SHA256SUMS -Pattern "^[0-9a-f]{64}  $([regex]::Escape($asset))$"
if (@($entry).Count -ne 1 -or (Get-FileHash $asset).Hash -ne $entry.Line.Substring(0, 64)) { throw 'Checksum mismatch' }
& ".\$asset" agent-workspace
```

The installers prepare the checkout only. The isolated setup below uses Orca Desktop on macOS.

## Link the bot to the checkout

1. Keep the [checkout](../README.md#try-it-locally) at a stable, trusted path. Bot links follow local edits immediately.
2. In Orca, open **Bots → New bot**. Set the name to **Platform Lead** and copy [its role](../bots/platform-lead/SOUL.md) into the bot's SOUL. Preserve existing safeguards. Choose the agent and review its permissions. Leave connectors off for the first check.
3. From the repository root, link the skills and verify them. Use the actual bot directory if it differs.

```sh
export BOT_HOME="$HOME/.orca/bots/platform-lead"
python3 scripts/bot-skills.py "$BOT_HOME" --link
python3 scripts/bot-skills.py "$BOT_HOME"
```

The check prints `Platform Lead verified 2 skills`. Start a fresh chat and send the [local intake request](../tests/fixtures/intake.txt). Expect the bot to identify its role, state the two-cycle correction limit and keep the request local.

Repeat for each specialist, using the exact name from its SOUL. The linker adds missing links and refuses conflicts. After changing [assignments](../skills/roles.txt), rerun it and review obsolete links manually.

## Enable isolated work

Install [Docker Sandbox Workspaces](https://github.com/soulbah/sbx-orca) through the setup command below. It provides the native plugin panel, pairing and instance lifecycle used by the bots.

The verified macOS configuration uses Orca Desktop 1.4.315, SBX v0.57.0 and Docker Sandbox Workspaces 2026.1220.7. Install Bash, Git, Python 3, jq and curl. Sign in to Docker and configure agent authentication for the guest separately. Run these commands from the repository root.

```sh
orca status --json
sbx ls
scripts/setup.sh
```

Setup requests plugin installation from the community catalog if missing. If approval is required, review the publisher, release fingerprint and local execution rights. Pass the approved fingerprint as `ORCA_PLUGIN_APPROVAL` only for that installation. Setup stops on a version mismatch. Review the [plugin release](https://github.com/soulbah/sbx-orca/releases/tag/v2026.1220.7) before changing versions.

### Authorize the base configuration

Setup prints the plan and its approval hash. A missing grant stops setup before it creates an automation.

1. In **Docker Sandbox Workspaces**, save the absolute path to [base.sbxenv.yaml](../sandbox/environments/base.sbxenv.yaml).
2. Choose **Preview saved configuration**. Expect Codex, two CPUs, 4 GB, skill sharing off and the plugin's Orca Server kit. No project directory should be mounted.
3. Choose **Authorize saved configuration** after reviewing the plan. Run `scripts/setup.sh` again.

**Approval covers every process running under the same local account**, in Workspace and Mission modes. Use **Revoke approval** to stop unattended use. A change to paths, file order, content or the effective plan requires a new review. Preserve existing files while their instances depend on them.

### Verify the setup

Setup prints the ID of a paused intake automation. Repeating setup returns the same ID. The check uses Codex Terra at high effort in a new chat. Verify model access before running it. Set `ID` to that value to run the local check on demand.

```sh
orca automations run "${ID:?Set ID to the paused automation ID}" --json
orca automations runs --id "$ID" --json
```

For a first isolated run, use the [Workspace request](../tests/fixtures/workspace.txt) with a fresh request key and instance ID. Verify the worker reports the requested commit and a clean checkout. Replay the same request in the same chat to inspect existing work.

## Shared skills

Specialized profiles use the native SBX catalog. Inspect it with `sbx skills ls --json`. Use a clean checkout of the reviewed default branch and confirm Git access. Stop if the store contains unrelated entries or conflicting sources.

For an empty store, run this in Bash from the repository root.

```bash
names=()
for path in skills/*/SKILL.md; do names+=("$(basename "$(dirname "$path")")"); done
sbx --no-input skills add soulbah/agent-workspace --skill "$(IFS=,; echo "${names[*]}")"
```

Authorize the [ordered files for your profile](../sandbox/README.md) and run `scripts/setup.sh platform-engineering` or substitute the profile name. Setup compares the exact catalog and complete directories against this checkout. Git installation needs native repository access and has no documented revision pin. Record the verified checkout SHA. Rebuild the names array above before updating. With consumers idle, update only those names via `sbx skills update "${names[@]}"`, verify again and start fresh sessions. Keep unrelated host skills out of the store. A read-only guest sees the whole store at startup. Role selection controls context, not permissions.
