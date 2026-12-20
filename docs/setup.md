# Mac setup

Tested on Orca Desktop 1.4.315, SBX v0.57.0 and Docker Sandbox Workspaces 2026.1220.7. For an older installation, review and run `orca plugin update soulbah.sbx-orca` first. Verify the publisher and release fingerprint if Orca requests approval. See [validation details](acceptance.md). Use Bash, Git, jq, curl, Python 3, a trusted checkout at a stable path and a signed-in Docker account. Check `orca status --json`, `sbx ls`, `orca skills get orchestration` and `orca skills get orca-cli`. Use ORCA_CLI_COMMAND when provided by the managed session.

## Manual bot configuration

Create the host Lead under Bots → New bot. Use the exact name from [its SOUL](../bots/platform-lead/SOUL.md). Copy the role into the bot’s SOUL, preserving existing safeguards. Repeat for the other eight [roles](../bots/) when activating them. Choose an authorized harness and review permissions, connectors and project access. Leave generated bot.json, README.md and memory alone.

Each specialist can coordinate its own Run. Test with a scoped synthetic question, then request one isolated worker. Verify the specialist owns its Item and Run and reports directly without a Lead dispatch. When the coordinator cannot inspect the checkout itself, budget a second worker for independent review.

After creating each bot, link the trusted checkout and its assigned skills once. Run from the repository root with the actual bot directory. The helper matches the native bot name to its SOUL, adds missing links and refuses conflicts. Omit `--link` to check without writing. Rerun after changing [assignments](../skills/roles.txt). Review obsolete links manually, since other tools also use the skills directory.

```sh
python3 scripts/bot-skills.py "$HOME/.orca/bots/platform-lead" --link
```

These links follow local edits. Use a reviewed checkout protected from untrusted writes. No development skills are required. Authorize tracking, socket calls and remote dispatch in the request. For development tests select native Codex gpt-6.1-terra high. For Claude follow the [dispatch guide](../skills/mission-delivery/references/models.md) and [SBX authentication instructions](https://docs.docker.com/sandboxes-cli/agents/claude-code/). Host login does not establish worker authentication.

## Native setup

Run `scripts/setup.sh` from the checkout. Set BOT_HOME to the actual bot folder for a specialist. The default is Platform Lead. The script checks tools, requests plugin installation if missing, wakes an idle plugin through its native panel if the socket is missing, waits for connectivity, prints the plugin plan and approval hash, checks the saved grant and prepares a disabled smoke automation. It never edits bots. If Orca requests approval, verify publisher soulbah, version, commit and Mac execution rights. Rerun with ORCA_PLUGIN_APPROVAL set to Orca’s fingerprint for this exact version only. Review drift before accepting changes. Inspect duplicates and mismatches without overwriting existing objects.

In Docker Sandbox Workspaces save only the canonical path of [base.sbxenv.yaml](../sandbox/environments/base.sbxenv.yaml) for testing. Preview saved configuration should show Codex, 2 CPUs, 4 GB, skills off and only the Orca Server kit, with no project mount. After review, Authorize saved configuration grants unattended use in both modes to **every process running as the same local account**. Revoke approval withdraws it. The [plugin](https://github.com/soulbah/sbx-orca/blob/main/docs/automation.md) requires this initial authorization once per configuration. Never automate the click or write to plugin storage.

If setup reports a missing grant, rerun it after the initial panel approval. Review [additional profiles](../sandbox/README.md) separately, including exact paths and order. Preserve existing inputs at their original locations while their instances exist. Recheck changes before authorizing them.

## Shared skills

Orca bot import migrates another app's bots. It does not apply the role map to existing homes. Keep the native directory links above. SBX has a separate persistent catalog. From a clean reviewed checkout matching the trusted default branch, inspect it before any installation. Stop on unrelated entries or conflicting sources. For an empty store:

```bash
sbx skills ls --json
names=()
for path in skills/*/SKILL.md; do names+=("$(basename "$(dirname "$path")")"); done
sbx --no-input skills add soulbah/agent-workspace --skill "$(IFS=,; echo "${names[*]}")"
scripts/setup.sh platform-engineering
```

Check each intended profile by name. Setup compares the exact catalog and complete directories against this checkout. Git installation needs native repository access and has no documented revision pin. Record the verified checkout SHA. With consumers idle, update only those names via `sbx skills update "${names[@]}"`, verify again and start fresh sessions. Never import all Mac skills. A read-only guest sees the whole store at startup. Role selection controls context, not permissions.

## Verify

Run setup again and expect the same automation ID. Use `orca automations run "$ID" --json` with that ID, then `orca automations runs --id "$ID" --json`. Expect the selected bot’s role, a two-cycle limit and local triage without workers. Continue with the [test scenarios](../tests/README.md). A completed automation can precede worker reports. Inspect the Item and Run through final verification.
