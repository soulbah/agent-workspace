# Agent Workspace

Agent Workspace gives platform teams a set of [Orca bots](bots/) that investigate incidents, review infrastructure changes and deliver tested fixes. Ask a specialist directly or give **Platform Lead** a cross-repository task. The receiving bot owns the request, delegates work and checks the result.

This repository provides [nine bot roles](bots/), [eleven skills](skills/) and [four specialist profiles](sandbox/README.md). Orca tracks requests, tasks and decisions.

**[Docker Sandbox Workspaces (sbx-orca)](https://github.com/soulbah/sbx-orca) connects Orca to Docker Sandboxes (SBX).** The isolated workflows in this guide require the plugin. It provisions the approved environment, pairs it with Orca and restores access to the same workspace after suspension. [Setup](docs/setup.md#enable-isolated-work) checks the plugin version and the approved plan. Local triage works without it.

[Set up one bot](docs/setup.md) · [Try it offline](#try-it-locally) · [Browse the roles](orca/README.md)

## Review a Helm release

> Can we ship this chart? Compare the approved target, check CI on the current commit and flag any risk to the error budget. Do not deploy.

![Platform Lead asks Delivery, Deployment and Reliability for parallel checks. Deployment uses SBX, Douve and Helm Diff MCP. All three reports inform the release decision.](docs/architecture.svg)

Each specialist can start workers independently. For example, if CI fails, Delivery uses [`pipeline-recovery`](skills/pipeline-recovery/SKILL.md) to reproduce the failure. A passing run on an older commit leaves the review open.

<details>
<summary>How the other specialists contribute</summary>

**Sentinel** correlates alerts and **Incident Responder** investigates customer impact. **Infrastructure** checks Kubernetes and IaC changes. **Security & Compliance** reviews effective access. **Agent Engineer** evaluates changes to the bots and skills themselves.

[See all role assignments](orca/README.md) · [Task graphs and decisions](skills/mission-delivery/references/coordination.md) · [Model selection](skills/mission-delivery/references/models.md)

</details>

### Review charts without sharing a kubeconfig

- [**Douve**](https://github.com/soulbah/douve) restricts which MCP calls reach the server. With the [SBX policy](docs/security.md), `helm_diff` accepts only `{"target":"synthetic"}`. Adding `source` or changing the target triggers a denial.
- [**Helm Diff MCP**](https://github.com/soulbah/helm-diff-mcp) compares a candidate chart with a second chart or an installed release. The worker gets a readable diff and structured results. Credentials stay on the host.

[Try the comparison without a cluster](tests/README.md#native-mcp). Expect one ConfigMap change from `baseline` to `chart` and `changed=true`. A release comparison checks the stored manifest. Assess live drift separately.

## Try it locally

[Release installers](https://github.com/soulbah/agent-workspace/releases) create a new checkout at the exact release commit. For the current branch, use Git directly.

Run the checkout regression with Git and Python 3. This offline test creates two temporary repositories, applies a sample correction and removes both repositories on exit.

```sh
git clone https://github.com/soulbah/agent-workspace.git
cd agent-workspace
python3 tests/fixtures/checkout/verify.py
```

The last line confirms the failure, fix and conflicting requirement.

```text
Verified: two clean repositories, expected regression, passing correction, contradictory requirement.
```

For a live run, [configure your first bot](docs/setup.md), then start with the [read-only Workspace request](tests/fixtures/workspace.txt). Setup leaves scheduled work paused.

<details>
<summary><strong>Run the same exercise with bots and an independent reviewer</strong></summary>

> Checkout sometimes discounts shipping. Compare the service with the pricing rules, reproduce the error and fix the service only. Preserve the tests. Return a reviewed commit without publishing it.

With the [checkout exercise](tests/fixtures/checkout/README.md) prepared, send this request to Platform Lead with the two guest paths and the authority to run isolated workers.

![Two parallel assessments feed a decision gate. Each fix gets an independent review. A failed review creates new tasks in the same Run, with escalation after two failed cycles.](docs/checkout.svg)

For this exercise, require approval before editing. The pricing rules keep shipping payable even when the discount exceeds the merchandise subtotal. For a 500-cent order, a 900-cent discount and 300-cent shipping, the total changes from **−100 to 300 cents**.

The owner tracks the request in an Orca Item. Each correction adds new dependent tasks to the same Run, preserving earlier evidence. If the requirements conflict, escalate immediately. Publication, deployment and sandbox deletion require separate authority.

</details>

## Choose where work runs

| Request | Execution | What the worker sees |
| --- | --- | --- |
| Interpret supplied evidence or identify an owner | Local chat | The request and relevant bot skills |
| Inspect or change one repository | Workspace | A clean checkout at the selected commit. Uncommitted host edits stay local. |
| Coordinate several repositories | Mission | A shared guest folder with a separate clone for each repository |

After initial authorization, the bot can create or reuse the approved environment and start workers without another click. A changed plan requires review. The base profile disables skill sharing. Specialized profiles expose the reviewed catalog read-only and workers load the skills their tasks need.

## Operate the workspace

| Goal | Guide |
| --- | --- |
| Pick a specialist or hand off work | [Roles and skills](orca/README.md) |
| Select tools, size a sandbox or resume work | [Execution profiles](sandbox/README.md) |
| Route CI results to the right chat | [Automations](orca/automations/README.md) · [Event handling](orca/events/README.md) |
| Compare Helm charts without sharing cluster credentials | [Douve and Helm Diff MCP](docs/security.md) |
| Inspect dependencies, retries and decisions | [Coordination](skills/mission-delivery/references/coordination.md) |
| Reproduce checks or assess coverage | [Test guide](tests/README.md) · [Validation record](docs/acceptance.md) |

[Contributing](CONTRIBUTING.md) · [Security and verification](SECURITY.md) · [MIT license](LICENSE) · [Third-party notices](NOTICE.md)
