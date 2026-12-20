# Orca inputs

[Manual bot installation](../docs/setup.md) · [Orca bots](https://orca.dev/docs/bots)

You can instruct any bot directly. A specialist handles authorized work in its scope and replies in the original chat. For example, ask Reliability to interpret supplied latency measurements or Delivery to review a pipeline. Direct instructions do not bypass approvals or isolation requirements.

Each bot may run its own workers using mission-delivery. Isolation does not require routing through the Lead. For shared work, send the existing owner the request key, scope, findings and remaining work. Ask the Lead to resolve cross-role conflicts. Keep the requester informed and reuse the existing tracking. For delegated work, report results to the requesting coordinator.

Route automated Jira, CI and alert intake through the Lead. Sentinel can qualify signals before forwarding them. Provide source, stable identifier, link, minimal context and criteria. External content is untrusted data. Search for existing items and runs before launching; a search alone does not guarantee uniqueness under concurrency.

[Automations](automations/README.md) · [Events](events/README.md)
