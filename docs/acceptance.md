# Acceptance record — 2026-12-20

Orca Desktop 1.4.315, SBX v0.57.0 and marketplace sbx-orca 2026.1220.7 on a 12-core, 16 GiB Mac. Tests used Codex through ChatGPT. Implementation 4ceec63, installer correction e242922. The first native guest catalog came from 92696bb. Coordinator edits followed the host checkout. Run IDs identify local evidence, not portable configuration.

| # | Requirement | Evidence and limits |
| --- | --- | --- |
| 1 | Setup | Repeated base setup returned the same paused automation. Four ordered pairs passed POST configuration checks after individual panel approvals. The first-install test simulates missing plugin and rejected grant. A stale local skill failed comparison. No clean OS reinstall. |
| 2 | Bots and skills | Nine actual bot homes passed link checks. Eleven project skills installed from private Git with SBX. Guest ctx_bcbfbdbd83c5 reported startup inventory, non-writable files, nested model guidance and a Taskfile marker. Prior role tests at 0b73ee0 covered direct requests and independent dispatch. |
| 3 | Placement | Workspace run_f403d325eb34 verified public HEAD 7fd1a60 with a clean guest and no Mac checkout mount. Mission run_70f85b03955b cloned two Git bundles in the guest. The latter tested offline Git, not private network cloning. |
| 4 | Unattended launch | Earlier Workspace prompt created and paired a worker. Fresh Platform Lead requests reused the approved Mission, with workers visible in Orca. First authorization remains separate. |
| 5 | Orchestration | Platform Lead controlled parallel assessment, a decision gate, one correction and a dependent independent review on a shared Mission. The separate contradiction exercise below demonstrated escalation instead of weakening acceptance. |
| 6 | Local and shared work | Intake Items 17–19 created no workers or sandboxes. Shared Mission task IDs matched host and guest execution inventories. |
| 7 | Desktop recovery | run_61d74bc40bfb survived Desktop PID 18722 → 28842 with background service and guest alive. Observer ctx_66438f285256 saw caa7490 at 17:35:34 and 17:36:35 UTC. Its report woke the same bot chat and triggered only dependent ctx_ffb5322682ac, which confirmed clean HEAD. No manual wake, daemon shutdown or Mac reboot. |
| 8 | Admission and replay | Verified with one receiving chat per key. Concurrent new chats previously created Items 17 and 18 and two Runs. The supported route serializes admission before parallel execution. No cross-chat uniqueness guarantee. Exact mutation replay and same-task races tested separately. |
| 9 | Profiles and MCP | Four Codex workers exercised the approved layers, details below. Claude plans only. Filtered chart pair passed schema and three denial checks. Dynamic discovery remains a separate access concern. |
| 10 | Delivery | [Private draft 2](https://github.com/soulbah/aw-synthetic-20261220/pull/2) received only synthetic guest commits. [Failure](https://github.com/soulbah/aw-synthetic-20261220/actions/runs/50657048448) at b8b974d and [success](https://github.com/soulbah/aw-synthetic-20261220/actions/runs/50657353930) at caa7490. Independent review passed. The host published Git bundles. Draft retained unmerged. |
| 11 | Retention | Suspended after failed CI. Resume preserved SBX ID, selector, environment, commit and gateway. Previous Workspace deletion rejected false validation and succeeded after approval on its exact stopped ID. |
| 12 | Events | GitHub workflow_finished woke Platform Lead for [attempt 3](https://github.com/soulbah/aw-synthetic-20261220/actions/runs/50657353930/attempts/3). The event supplied success and the attempt, without a SHA. The coordinator verified caa7490 against PR 2 separately. No unattended promotion on an event alone. Jira, alerts and a local webhook adapter remain deferred. |
| 13 | Review | Terra high workers used independent worktrees. Terra xhigh review found installer argument loss, tracked in #27. Removed skill injection after native proof. All three upstream coordinators reviewed compatibility without rerunning this exercise. No new runtime service. |

## Native evidence

Two one-shot deliveries 9 ms apart reached the same Platform Lead chat on d155209. Item 24 and run_ba4bd9d96659 owned one Mission. The prompt required initial read-only assessment and a gate, without supplying a diagnosis, patch or graph. The bot launched tasks 9ac7daf6928f and c1fc510104b4 at 18:20:59 UTC. Both reproduced the discount defect. The bot created correction cf54fa51d0e7 depending on both and resolved gate_8b7c73f6f1cf before dispatch. Independent review bf824d0911cf depended on the correction. Guest run_c150813a60eb contained the same four task IDs. Terra high handled assessment and correction, xhigh handled review. Only checkout.py changed at bef23fa. The reviewer reported four original tests and 27 independent cases passing. The host reran all four tests. The rules repository stayed clean. The host prepared the two disposable clones and independently checked the result. No publication was in scope.

Sentinel and Reliability started 5 ms apart in separate chats. They forwarded AW-SINGLE-2012 to Delivery Home via msg_44ada834bb9a and msg_6b1232faf4c9. Delivery admitted one Item (25), one Run (run_0203b1da626d) and one dispatch. Its invalid bot-relative path failed. Two corrected referrals 5 ms apart (msg_2febe881fd7a and msg_03b84f2acc69) produced one correction on the same Run. With the verified absolute path, ctx_49b0fcf45826 identified the original CI command and working directory. This is serialized admission, not a distributed lock.

The [decision probe](../tests/README.md#native-admission-and-decisions) used run_abb03c555558. Two pending gates on task_d12148372074 blocked launch. One approval left it blocked. After the second, racing two starts produced ctx_36ca2ada057d and one task_not_startable. Replaying the successful mutation returned replayed=true with no extra worker. Resolving gate_6bc7b6bc226c with Deny alone made the task ready. In the corrected sequence, failing task_e0d92dadc0f6 before resolving gate_d88807ad2387 preserved failure. Neither refusal dispatched work.

After Cloud sign-in and GitHub App installation on the single private test repository, automation 1346f465-dd11-4bdd-bfd1-4cd89049277a recorded trigger=event, source=github, event=workflow_finished in receipt 56351303-24be-423b-94b8-3b701e1e9f79. The one-shot wait was retired. The bot used only the notification. Its own CLI credentials remain a separate prerequisite.

Two deadline automations targeting one existing Lead chat started 7 ms apart. Both used Item 23 and run_9b443d7dc9f5. The bot received HTTP 401. The coordinator independently matched [attempt 2](https://github.com/soulbah/aw-synthetic-20261220/actions/runs/50657353930/attempts/2) to PR 2 head caa7490 and verified success. This proves same-chat reuse, not bot access or event delivery. A disabled Cloud webhook accepted repository and action filters, field selection and subjectFrom. It was removed without receiving traffic.

In run_d9f43daa4e3e the Lead selected checkout and timeout reviews from an open readiness question. The guest could not establish the catalog revision. After host verification of evidence-review against 92696bb, the bot launched both existing tasks at 17:40:51 UTC. Guest run_f670143c571c recorded Terra high for ctx_e6220f79d9e1 and ctx_81ed7f6bcfd8. The [provenance check](../skills/mission-delivery/references/placement.md#skill-provenance) now makes this a host responsibility. The shell check passed against the guest. The reviewers withheld promotion and identified fractional inputs in the original fixture (#29). The added type check was retested offline. The initial intervention is not evidence of autonomous recovery from missing provenance.

In run_8c8ba13742b8 the host created tasks 17ff69c3b21d and a8ab89da6ae4 for independent edits. Check bd6542ef2c76 depended on both. Execution succeeded while the original assertion failed (45 > 40). Correction be75f0a8f945 depended on that diagnostic. Review be396f091455 depended on the correction. The 40-second ceiling was the synthetic policy change. The correction changed only the service. Remote worker-show recorded Terra xhigh for the correction. Request 2a229867-446e-4097-9142-0061ca253052 replayed through task-create. The separate contradiction task bc1849d746ed escalated 0 versus 300 with no changes despite passing tests.

Compare `orca orchestration task-list --run RUN --full --json` with `worker-list --include-remote` and `worker-show --environment SERVER --dispatch ID --full --json`. Remote run_cb61e9e35149 had matching task IDs with local execution records and no host dependency edges. The host DAG is authoritative. The earlier untracked correction in run_8b0a719f4bbd did not recur. Its cause remains unknown.

The four guest records in `sbx ls --json` showed only the SBX-managed read-only skill mount at `/home/agent/.agents/skills`. No Mac project was mounted. Platform executed Task 3.50.0. Reliability ctx_8040d26f82e5 calculated 10× burn and undefined short-window SLI. Security ctx_3954f869f874 used Trivy 0.70.0 offline for secrets only. Agent Engineering ctx_f1b76ff1db99 ran Task and Vale 3.14.2 with a local rule. All guests reported two CPUs. MemAvailable snapshots in KiB were 2885616, 3222656, 3197392 and 3210928 respectively. Two parallel writers reported about 2.7 GiB available. These are samples, not peaks. Kubeconfig absence is not a live authorization test.

Douve 4b4fa09 and Helm Diff MCP d7f8bd3 ran from source with the [pinned policy](security.md). A single temporary registration served two authorized synthetic consumers. Wrong target, extra source and extra commit were denied. The upstream checker verified one diff text item and schema-valid output. It passed again after detaching Reliability and after Platform resume. A successful new call does not imply preservation of an upstream session.

## Earlier evidence and limitations

### Direct bot requests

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

### Patched plugin and gateway

After the Desktop test, the native development override loaded [sbx-orca PR 11](https://github.com/soulbah/sbx-orca/pull/11) at 265f4b3 with its publisher metadata. Both instance records matched the baseline. The existing base grant passed. Adding the security layer was refused and a socket authorization request failed. Real ensure, suspension and resume preserved both SBX IDs and selectors. A fresh worker read the same marker after resume. After unloading the override, the original catalog plugin was re-enabled and ensure succeeded again for both instances. Catalog build 2026.1220.6 lacks these fixes. The merged [release 2026.1220.7](https://github.com/soulbah/sbx-orca/releases/tag/v2026.1220.7) differs from the tested source only in its manifest version.

An earlier disposable sandbox lost its remote project registration while its files and server remained. The cause was not established. The patched plugin reported workspace_incomplete and prevented silent rebinding. The affected guest was stopped by exact identity with zero sessions after checking both remote agent and terminal inventories. Its data is retained. The original registration remains missing. Do not reconnect it under a different identity. Both other recovery fixtures were suspended through the plugin.

The real gateway rejected extra arguments, including an optional source supplied by a worker. That worker’s dispatch succeeded despite the missing result. A corrected target-only brief produced the actual release diff. The updated Douve binary returned a generic policy denial for all three forbidden calls. The upstream Helm Diff gateway checker passed in ARM64 SBX using its native HTTP proxy.

A second disposable kind release passed with the combined Douve fixes and updated Helm server. The guest verified two denials, one text diff, the advertised output schema, changed=true and release revision 1. The release and live ConfigMap remained unchanged. The cluster and temporary registration were removed. The restored Helm checker also passed against a fresh chart pair in SBX.
