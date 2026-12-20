# Choose a bot

Send a request to the specialist who can verify the outcome. Include the target, allowed actions and evidence you expect. For work across teams, give Platform Lead the request once. Each bot can start its own workers.

| Bot | Example request | Specialist skills |
| --- | --- | --- |
| [Platform Lead](../bots/platform-lead/SOUL.md) | Reconcile the checkout service with its pricing contract. | Shared skills only |
| [Sentinel](../bots/sentinel/SOUL.md) | Group duplicate alerts by impact and time. | `incident-triage`, `telemetry-analysis` |
| [Incident Responder](../bots/incident-responder/SOUL.md) | Trace checkout errors to the first failing dependency. | `incident-triage`, `telemetry-analysis`, `kubernetes-diagnosis` |
| [Reliability](../bots/reliability/SOUL.md) | Estimate error budget burn from request counts. | `telemetry-analysis`, `slo-evaluation` |
| [Infrastructure](../bots/infrastructure/SOUL.md) | Identify replacements in a Terraform plan. | `iac-review`, `kubernetes-diagnosis` |
| [Deployment](../bots/deployment/SOUL.md) | Compare a chart with the installed release. | `deployment-review`, `kubernetes-diagnosis` |
| [Delivery](../bots/delivery/SOUL.md) | Reproduce a failed check on the current PR head. | `pipeline-recovery`, `deployment-review` |
| [Security & Compliance](../bots/security-compliance/SOUL.md) | Reduce a workload’s permissions to one ConfigMap. | `security-review`, `iac-review` |
| [Agent Engineer](../bots/agent-engineer/SOUL.md) | Compare two skill revisions on identical inputs. | `agent-evaluation` |

Every bot uses [mission-delivery](../skills/mission-delivery/SKILL.md) to coordinate work and [evidence-review](../skills/evidence-review/SKILL.md) to check results. The [assignment file](../skills/roles.txt) controls which additional skills the [installer](../docs/setup.md) links.

## Keep one owner

For a request already in progress, send the key, evidence and remaining question to its owner. Ask a question for advice or send a handoff for action. A status update alone does not wake the recipient. The owner returns the decision to the original chat.

Route [automated requests](automations/README.md) to one receiving chat. Use the same [event key](events/README.md) when multiple bots report the same problem.
