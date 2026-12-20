# Validation record

The [test guide](../tests/README.md) reproduces these scenarios with disposable inputs. The 2026-12-20 reference environment uses Orca Desktop 1.4.315, SBX v0.57.0, sbx-orca 2026.1220.7 and Codex on a 12-core host with 16 GiB RAM. Results below distinguish native runs from offline simulations.

| Capability | Observed result |
| --- | --- |
| Setup | Repeated setup returns the same paused automation. Four separately approved profile pairs pass. The offline installer test covers first installation and a rejected grant. |
| Direct delegation | Each of nine bots owns one Item and Run with two local Terra high dispatches. Infrastructure also resumes a Mission and verifies its marker remotely without a Lead handoff. |
| Skills | All nine bot directories match their assignments. The guest lists eleven read-only skills and opens a nested model reference. A stale copy fails host verification. |
| Placement | Workspace reports clean HEAD `7fd1a60`. Mission uses two Git bundles. Neither exposes the host checkout. |
| Provisioning | An approved Workspace launches unattended. Platform Lead reuses an approved Mission. Changing the approved layers blocks reuse. |
| Local work | Three intake requests leave worker and sandbox inventories unchanged. |
| Parallel work | Two independent assessments precede a gated service fix and a separate review. Host and guest task IDs match. The host retains the dependency graph. |
| Recovery | Restarting Desktop with the service and guest alive wakes the original chat on completion and starts only the dependent verifier. A host reboot falls outside this test. |
| Admission | Concurrent requests in one owner chat share a Run. Separate receiving chats can duplicate work. |
| CI | A private draft PR fails at `b8b974d` and passes at `caa7490`. A GitHub `workflow_finished` notification wakes the bot on attempt 3. The coordinator verifies the missing SHA separately. |
| Retention | Suspension during failed CI preserves the instance, environment, selector and commit on resume. Deletion rejects incomplete validation and succeeds on the approved stopped Workspace. |
| Helm | A chart pair passes the positive check and three denial checks. A separate kind release remains unchanged after comparison. |
| Independent review | Terra xhigh identifies lost installer arguments on first install. The regression test covers the fix at `e242922`. |

## Native evidence

### Task graphs and decisions

In `run_ba4bd9d96659`, two deliveries arrive 9 ms apart. Platform Lead creates one Item and one Mission. Two Terra high workers reproduce the checkout failure. After scope approval, only `checkout.py` changes at `bef23fa`. A Terra xhigh reviewer verifies four original tests and 27 independent cases. The rules repository stays clean.

The [gate probe](../tests/README.md#native-admission-and-decisions) in `run_abb03c555558` blocks dispatch until both approvals arrive. Two simultaneous starts then produce one dispatch. Replaying the successful request returns the same dispatch. **Resolving a gate with “Deny” alone makes the task ready.** Failing the task first keeps it blocked after resolution.

In `run_8c8ba13742b8`, a successful diagnostic dispatch reports a failed assertion (45 > 40). A dependent correction reduces the service timeout to 40. Independent review passes. A separate contradictory checkout request escalates without edits despite passing tests.

### Recovery and replay

In `run_61d74bc40bfb`, the worker observes the same commit before and after Desktop restarts. Its report starts one verifier on the same Run. With two separate referrals from Sentinel and Reliability, Delivery admits one Item and one dispatch in `run_0203b1da626d`. Corrected referrals add one correction after an invalid path.

The [plugin recovery test](https://github.com/soulbah/sbx-orca/pull/11) preserves both sandbox identities and selectors across suspension. A missing remote registration returns `workspace_incomplete` and blocks silent replacement. Retain the original data for investigation.

### Specialist profiles

All four Codex guests report two CPUs and a read-only skill mount. Available memory ranges from about 2.75 to 3.1 GiB at sampling time. These readings do not measure peak usage.

| Profile | Guest observation |
| --- | --- |
| Platform engineering | Task 3.50.0 prints a known marker. The worker reads a nested reference from the shared catalog. |
| Reliability | A 1% error rate against 99.9% availability gives 10× burn. Zero short-window traffic leaves that SLI undefined. |
| Security | Trivy 0.70.0 scans a harmless file offline for secrets. Vulnerability coverage requires a separate scan. |
| Agent engineering | Task runs and Vale 3.14.2 detects the expected violation using a local rule. |

### Filtered comparison

Douve `4b4fa09` and Helm Diff MCP `d7f8bd3` use the [reviewed policy](security.md). A wrong target and extra `source` or `commit` fail. The upstream checker receives one text diff and schema-valid structured output. The check still passes after detaching one consumer and resuming the other.

A separate disposable kind comparison returns `changed=true` and release revision 1. Both the stored manifest and live ConfigMap retain the baseline. The test removes the cluster and temporary registration.
