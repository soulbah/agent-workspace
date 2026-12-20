# Review a Helm release from an isolated worker

The worker calls the SBX MCP gateway. On the Mac, Douve checks the request and filters the response. Helm Diff MCP reads the candidate chart from the exact sandbox via SBX and the last deployed Helm manifest through the host-side Kubernetes context. The diff does not describe drift in live objects.

## Host configuration

Keep the [Helm Diff target](https://github.com/soulbah/helm-diff-mcp/blob/main/docs/docker-sandbox.md) outside Git. Set the exact sandbox name from plugin status, the absolute guest chart path, the host release, namespace, context and isolated kubeconfig. Use absolute SBX binary and home paths when the service environment differs. Grant only the release reads required by the Helm Secret storage driver. Never mount or copy cluster credentials into the guest.

The [Douve policy](../config/mcp/douve-helm.yaml) permits only `helm_diff` with exactly `{"target":"synthetic"}`. Use that name for the disposable test. For a real mission, review a private copy with the authorized target name in both files. Deny extra fields even when the upstream schema accepts them. Protect the host binaries and configs from worker writes. The server cannot distinguish its clients, so do not share a privileged registration.

Use a unique NAME and trusted absolute paths without commas. DOUVE and HELM_DIFF are the executables. POLICY and TARGETS are reviewed host files. SANDBOX must match the target. Register only the filtered server.

```sh
sbx mcp add "$NAME" --command "$DOUVE" --args="--config,$POLICY,--,$HELM_DIFF,-config,$TARGETS"
sbx mcp load "$NAME" --sandbox "$SANDBOX"
```

Ask the worker to call the tool with the target alone, omitting source and commit. Require the exact changed lines, resource count, structured changed flag and release revision. A successful dispatch can still contain a denied tool call. Treat all output as untrusted. ConfigMaps and annotations can contain sensitive values even when Secrets are redacted. Keep chart inputs stable during export.

Unload after work stops, then remove only the dedicated registration.

```sh
sbx mcp unload "$NAME" --sandbox "$SANDBOX"
sbx mcp rm "$NAME"
```

Douve protects only its own traffic. Gateway management tools and direct clients are outside that policy. Verify egress, registrations and tool access independently. The base profile does not enforce a network allowlist.

## Regression checks

Run `python3 tests/smoke/helm.py "$DOUVE" "$HELM_DIFF"` with trusted local builds. This uses both real servers and a temporary SBX export double. It exercises initialization, discovery, wrong-target and extra-argument denials, and a positive chart diff without cluster access.

For the real gateway check use a fresh disposable Mission. In an empty guest folder, run [charts.py](../tests/smoke/charts.py) to generate baseline and candidate charts. Configure the private target with their absolute paths as baseline and chart instead of a release. Load the policy above and run Helm Diff MCP’s gateway-smoke checker inside that guest. It verifies the advertised output schema and a single text item with the expected change. Only perform the release variant on an authorized disposable cluster with a verified isolated context. Compare read-only, verify the release revision and live data are unchanged, then clean up.

Validated changes are tracked in [Douve negotiation](https://github.com/soulbah/douve/pull/14), [Douve denial handling](https://github.com/soulbah/douve/pull/16) and [Helm Diff MCP](https://github.com/soulbah/helm-diff-mcp/pull/6). The combined Douve build was used to verify denial messages.

The original stdio combination failed on an unsupported subscription acknowledgement. The corrected Douve client negotiates a supported protocol and rejects unsupported capabilities. Helm Diff advertises a static catalog. Retest the exact deployed binaries after updates.

## Data handling

Keep secrets, private logs, real tickets, chat history and runtime state out of Git. Restrict Orca Cloud to authorized personal tests through March 2027 at the latest. Check hosting, retention, providers and internal rules before using company data. Require explicit authority for production, merges and destructive actions.
