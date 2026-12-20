# Consuming filtered MCP tools

Use the smallest surface required for the task. A bot can delegate a comparison without holding an MCP registration itself. For host-side comparisons add the tool to that bot only. Remote workers use their SBX gateway. A bot's tools do not travel with its brief.

Use the reviewed [Douve SBX policy](https://github.com/soulbah/douve/blob/4b4fa09742cb10d008f6aeeae1b7470ac5022379/examples/helm-diff-sbx.yaml) and a private [Helm Diff MCP target](https://github.com/soulbah/helm-diff-mcp/blob/main/docs/docker-sandbox.md). Douve owns the policy and Helm Diff MCP owns target configuration. Keep binaries, configurations and cluster credentials on the trusted host. Confirm the target belongs to the exact ready sandbox from plugin status. Do not mix trust levels in one guest or assume the gateway can identify individual workers.

Before registration, verify that the policy allows only helm_diff, requires exactly the approved target and rejects additional fields. For the disposable synthetic test, verify the supplied policy file against the reviewed digest. Stop on mismatch. Use separately reviewed target-specific policies for other environments.

```bash
set -eo pipefail
test "$(shasum -a 256 "$POLICY" | cut -d ' ' -f1)" = 48902dffb7da45ce4f68cd1a2df83a3154771368fc4e38a807f8ca6cb8867dc9
```

## Native registration

Use trusted absolute paths without spaces, commas or shell metacharacters. DOUVE and HELM_DIFF are binaries, POLICY and TARGETS are external files. NAME must be unique to this test. Reject collisions in bot tools and SBX inventory. Run only the commands for the desired surface. Use the managed Orca executable when supplied.

```sh
orca bot tools --bot Deployment --json
orca bot tools add "$DOUVE --config $POLICY -- $HELM_DIFF -config $TARGETS" --bot Deployment --name "$NAME"
orca bot tools --bot Deployment --json
```

Open a fresh bot chat after registration. Check inherited tools too. Never register the unfiltered adapter alongside Douve.

```sh
sbx mcp ls
sbx mcp add "$NAME" --command "$DOUVE" --args="--config,$POLICY,--,$HELM_DIFF,-config,$TARGETS"
sbx mcp load "$NAME" --sandbox "$SANDBOX"
```

Gate use on the [native comparison test](../tests/README.md#native-mcp) with disposable inputs. A missing denial, unavailable tool or failed positive control blocks use. Remove the test route on failure. Douve protects only its own traffic. Review egress and other registered servers independently. Keep the candidate stable throughout the comparison.

When all consumers are idle, remove only registrations created for this test. Check both inventories again.

```sh
orca bot tools rm "$NAME" --bot Deployment
sbx mcp unload "$NAME" --sandbox "$SANDBOX"
sbx mcp rm "$NAME"
```

## Data handling

Keep secrets, private logs, real tickets, chat history and runtime state out of Git. Treat chart contents, annotations and diffs as untrusted and potentially sensitive. Restrict Orca Cloud to authorized personal tests through March 2027 at the latest. Check hosting, retention, providers and internal rules before using company data. Require explicit authority for production, merges and destructive actions.
