# Acceptance record — 2026-12-20

Mac with 12 logical CPUs and 16 GiB RAM. Orca 1.4.315, SBX v0.57.0, community plugin soulbah.sbx-orca 2026.1220.6 at 81faf43280d6. Tests used native Codex GPT-6.1 Terra high and xhigh through ChatGPT. The remote catalog offered high and xhigh. A launch setting does not independently attest provider-side effort.

## Observed end to end

| Exercise | Expected and observed |
| --- | --- |
| Setup and intake | Repeated setup reused the same paused AW-SYN-Intake automation. Running it on Platform Lead returned the role, two-cycle bound and local placement without a worker. |
| Workspace | AW-SYN-WORKSPACE-1220 started from one automation prompt. The Lead provisioned and paired the public checkout, started a remote worker and verified the requested clean HEAD 7fd1a60. No intermediate approval after base authorization. Replay returned the existing Item. Two simultaneous replays after deletion also returned that Item. One Run and one successful dispatch remained. The replies repeated stale retention information from the Item. The skill now requires a status check and lifecycle updates. After reconciling the Item, another replay confirmed deletion via the socket, preserved historical evidence and started no worker. |
| Mission | AW-SYN-MISSION-1220 reused a prepared fixture sandbox. Two workers ran in parallel on the same host in separate Git repositories. Delivery depended on both, reproduced the 45 > 40 failure and a correction reduced the timeout to 40. An independent reviewer used evidence-review, inspected histories and passed both tests. Five remote dispatches succeeded. The task listing returned four rows, so inspect worker-list too. |
| Git and CI | Both sandbox repositories were clean after correction. The host exported only synthetic fixtures to an authorized private repository. A draft PR failed on the expected assertion at 3d274ec, passed at c1d9417 and passed again at 9b23dc8 after an English docstring change. No merge. |
| Lifecycle | Unapproved requests failed in both modes. Workspace deletion with workValidated false returned retention_blocked while suspended. Resume preserved SBX ID, environment, selector and clean commit. After separate approval and another suspension, only the exact disposable Workspace was deleted. Mission remains suspended. |
| Gateway | A native Codex worker in SBX compared a candidate chart against a real disposable kind release through the gateway, Douve and Helm Diff MCP. One ConfigMap changed from baseline to chart, revision 1. The release and live ConfigMap stayed unchanged. The cluster, temporary credentials and server registration were removed. See [security checks](security.md). |

The initial Mission fixture directories and review skill were transferred with sbx cp. The two workers initialized repositories inside the guest. The full Git-clone exercise used Workspace. Runtime proof for review covers explicit skill use, not automatic discovery in every harness. The two remote scenarios ran before English translation of the prompts. Local intake was repeated after translation.

The guest reported 2 CPUs and 4,074,848 KiB total memory. Available memory sampled before and during two worker sessions was 3,373,824 and 3,116,528 KiB. These snapshots are not peak measurements. Start with two workers per instance and measure before raising concurrency.

## Local and simulated checks

- AW-SYN-01 used four real local Orca workers on temporary files. Two simultaneous starts against one ready review task produced one dispatch and one task_not_startable. Replaying a completed task also failed closed. Separate concurrent admissions may still create distinct tasks. No global exactly-once guarantee.
- The standalone Python scenario uses temporary Git clones and simulated CI. It verifies the exact failure before applying the fix.
- Eight specialized profile plans passed with and without host commands. SBX inspected three pinned mixins. Only the Codex base was provisioned and authorized. Both shipped skills passed OpenAI skill-creator validation.

## Direct bot requests

All nine installed roles matched their SOUL files with the native safeguards preserved. Each had both mission-delivery and evidence-review linked to the checkout. Each received a separate one-shot request at revision 0b73ee0 and owned its own Item and Run. Orca recorded two successful local dispatches per Run, all 18 admitted as native Codex gpt-6.1-terra high. The first worker inspected the request and a separate worker checked the result. The Lead scenario required explicit permission to create temporary Git fixtures. Duplicate triggers for Infrastructure and Platform Lead stopped before dispatch. Only the original sessions continued.

| Coordinator | Independently checked result |
| --- | --- |
| Platform Lead | Temporary Git scenario reproduced the timeout failure and passed after correction. |
| Infrastructure | Base declares two CPUs, 4 GB, skills off and no mounts. |
| Deployment | Candidate changes the example ConfigMap value from baseline to chart. |
| Delivery | CI runs ShellCheck and both offline Python checks on PRs and main pushes. |
| Sentinel | A recognized replay returns existing work without a new dispatch. |
| Reliability | Two failures per thousand yield 99.8% availability and consume 200% of a 99.9% SLO budget. |
| Incident Responder | Synthetic timeline gives three minutes to detection and ten minutes of downtime. |
| Security & Compliance | Only helm_diff with the synthetic target passes the argument policy. |
| Agent Engineer | Both skill names match their directories and all four reference files resolve. |

Infrastructure also resumed the suspended recovery Mission directly and dispatched a remote verifier. The worker confirmed the original directory and marker digest. This separate check exercised SBX placement without a Lead handoff.

## Desktop restart and independent dispatch

A one-shot automation ran Sandbox verification under a test-only Codex Terra xhigh override. The initial Luna-only conflict stopped before dispatch. The explicit owner decision resumed the same Item. No permanent bot settings changed. Neither the eight specialist bots nor Platform Lead coordinated this exercise.

The bot created a native two-task DAG and dispatched a marker writer into a new Mission. The completed writer unlocked a read-only verifier, intentionally held for restart. A separate Workspace worker confirmed the clean public commit. Orca Desktop exited and reopened with a new PID and runtime ID. The background Orca Agents service and the SBX guests remained running. This was a Desktop restart, not a Mac reboot.

The same bot chat, Item, Run, task IDs, dependency edge, writer transcript and retained Git worker session survived. Both plugin records matched their pre-restart digests. Native status and ensure returned the original SBX IDs, installations, environments and selectors without a new approval. After RESUME-CHECK the same bot started only the pending verifier. Two successful dispatches in total, one per task. The verifier reproduced the marker hash and the bot closed its Item.

Repeat with [the recovery prompt](../tests/fixtures/recovery.txt), fresh keys and an authorized bot. Compare the Run, task-list, worker-list, worker-read, bot chats and plugin status before and after restart. Never reuse runtime-scoped terminal handles.

## Patched plugin and gateway

After the Desktop test, the native development override loaded [sbx-orca PR 11](https://github.com/soulbah/sbx-orca/pull/11) at 265f4b3 with its publisher metadata. Both instance records matched the baseline. The existing base grant passed. Adding the security layer was refused and a socket authorization request failed. Real ensure, suspension and resume preserved both SBX IDs and selectors. A fresh worker read the same marker after resume. After unloading the override, the original catalog plugin was re-enabled and ensure succeeded again for both instances. Catalog build 2026.1220.6 lacks these fixes. The merged [release 2026.1220.7](https://github.com/soulbah/sbx-orca/releases/tag/v2026.1220.7) differs from the tested source only in its manifest version.

An earlier disposable sandbox lost its remote project registration while its files and server remained. The cause was not established. The patched plugin reported workspace_incomplete and prevented silent rebinding. The affected guest was stopped by exact identity with zero sessions after checking both remote agent and terminal inventories. Its data is retained. The original registration remains missing. Do not reconnect it under a different identity. Both other recovery fixtures were suspended through the plugin.

The real gateway rejected extra arguments, including an optional source supplied by a worker. That worker’s dispatch succeeded despite the missing result. A corrected target-only brief produced the actual release diff. The updated Douve binary returned a generic policy denial for all three forbidden calls. The upstream Helm Diff gateway checker passed in ARM64 SBX using its native HTTP proxy.

A second disposable kind release passed with the combined Douve fixes and updated Helm server. The guest verified two denials, one text diff, the advertised output schema, changed=true and release revision 1. The release and live ConfigMap remained unchanged. The cluster and temporary registration were removed. The restored Helm checker also passed against a fresh chart pair in SBX.

## Released plugin retest

The Mac was updated through the native community catalog to 2026.1220.7 at df37045. The publisher repository replaced the catalog mirror as the source. The catalog hash matched the local release entry. Orca reported a running non-development plugin. The original base approval passed the read-only configuration check. Setup rejected a copy at a different path and accepted the original. Both suspended instances resumed, accepted unattended ensure with unchanged identities and returned to suspended state. The Mission marker digest and clean Workspace Git commit matched the originals. Temporary automations and MCP registrations were removed.

## Outstanding checks

- Claude login and execution of specialized kits remain unverified. The nine role tests used Codex.
- No live Jira, external alert, webhook, production cluster or cloud access was exercised. The initial paused automations ran manually. The specialist tests used one-shot automations. The GitHub CI exercise was separate from Orca event ingestion.
- Initial profile authorization still requires the installed plugin panel. The PR adds preview, check and revoke through /v1/configurations. Version 2026.1220.6 does not provide it. No socket-based self-approval is assumed.

## Operational library and native MCP

Nine named role homes passed link checks. Eleven project skills passed format validation. At 56a07e3 nine remote Codex Terra high tasks in a shared base Mission each received a single operational skill and only the input from [its synthetic case](../tests/fixtures/skills.json). All nine reports satisfied the independent rubrics, including separating scheduling from readiness, rejecting stale CI and distinguishing no traffic from recovery. This evaluates judgment on supplied evidence. It does not establish access to a live monitoring system or cloud. A separate local Terraform 1.12.2 plan test using built-in terraform_data reproduced the 45 versus 40 assertion and passed at 40 without applying changes.

A fresh Deployment chat advertised its four assigned skills. Its private Orca tool and the worker’s SBX gateway both returned the same chart comparison. The first chat encountered a temporary cleanup restriction. A second chat used the in-memory brief at bb88b93 and its worker reported the matching revision. An independent remote reviewer compared the chart templates using embedded evidence-review without a guest skill installation.

The host served Douve 9470f61 with its [target-only policy](https://github.com/soulbah/douve/blob/4b4fa09742cb10d008f6aeeae1b7470ac5022379/examples/helm-diff-sbx.yaml) and Helm Diff MCP d7f8bd3. The [gateway probe](../tests/smoke/helm.py) rejected a different target, extra source and extra commit. The upstream checker confirmed one text diff and schema-valid structured output. Both native calls reported one modified ConfigMap, baseline to chart, with no additions or removals. This exercise used two charts in SBX. The earlier kind checks used a deployed release.
