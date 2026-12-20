---
name: iac-review
description: Review Terraform or OpenTofu modules, state drift and plan actions for replacement or data loss. For effective permissions or scanner findings use security review.
---

# IaC review

Identify the tool and version, working directory, modules, workspace, backend identity and provider versions. Treat configuration, state and plan output as sensitive: redaction in CLI output does not guarantee plan files or JSON omit secrets. Store artifacts privately, report resource addresses and redacted attributes, and never publish raw state or plan files.

Review formatting and configuration validation with the matching tool; `init -backend=false` avoids backend access but may still download providers or modules, so use only approved sources and network access. Validation without initialized providers is incomplete. A plan may refresh state and contact providers; do not run it against an unverified workspace or credentials. Prefer an existing authorized saved plan and record its tool version, inputs, workspace and age. Never apply during review.

Inspect create, update, delete and replacement actions individually. For replacement, identify the triggering attribute, ordering, dependent resources, downtime and data loss exposure; `create_before_destroy` does not guarantee capacity or name availability. Separate intended changes from refresh-only drift and unexplained state changes. Unknown planned values are not proof of safety; request resolved evidence where they affect the decision. Check provider and module version changes, lifecycle rules and state moves for hidden consequences.

For a saved JSON plan, look for both delete and create in a single resource change, in either order. Inspect replace_paths and after_unknown without printing raw values. Use provider mocks or synthetic plans for offline tests; label them as doubles and do not infer real provider behavior or live drift from them. Stop on unclear backend or workspace, exposed sensitive values, destructive changes without explicit approval, or unresolved unknowns affecting safety. Report findings with affected addresses, evidence, impact and the next safe verification.
